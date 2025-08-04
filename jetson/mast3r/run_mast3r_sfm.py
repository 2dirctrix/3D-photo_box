#!/usr/bin/env python3
# (C) 2024-present Naver Corporation, CC BY-NC-SA 4.0, no gradio
import os
import torch
import argparse
import numpy as np
from mast3r.cloud_opt.sparse_ga import sparse_global_alignment
from mast3r.image_pairs import make_pairs
import mast3r.utils.path_to_dust3r  # noqa
from dust3r.utils.image import load_images
from dust3r.utils.device import to_numpy
from scipy.spatial.transform import Rotation
import trimesh

def save_trimesh_scene(outfile, imgs, pts3d, mask, focals, cams2world, cam_size=0.05, as_pointcloud=True):
    # 그대로 가져온 부분
    pts3d = to_numpy(pts3d)
    imgs = to_numpy(imgs)
    focals = to_numpy(focals)
    cams2world = to_numpy(cams2world)
    scene = trimesh.Scene()
    if as_pointcloud:
        pts = np.concatenate([p[m.ravel()] for p, m in zip(pts3d, mask)]).reshape(-1, 3)
        col = np.concatenate([p[m] for p, m in zip(imgs, mask)]).reshape(-1, 3)
        valid_msk = np.isfinite(pts.sum(axis=1))
        pct = trimesh.PointCloud(pts[valid_msk], colors=col[valid_msk])
        scene.add_geometry(pct)
    else:
        raise NotImplementedError("mesh export not implemented here")
    rot = np.eye(4)
    rot[:3, :3] = Rotation.from_euler('y', np.deg2rad(180)).as_matrix()
    scene.apply_transform(np.linalg.inv(cams2world[0] @ np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ]) @ rot))
    scene.export(file_obj=outfile)
    print(f"[INFO] Exported 3D model: {outfile}")

def main():
    parser = argparse.ArgumentParser(description="MASt3R-SfM batch demo (no web)")
    parser.add_argument('--input_dir', type=str, required=True, help="Input images folder")
    parser.add_argument('--output_dir', type=str, required=True, help="Output folder for results")
    parser.add_argument('--model_name', type=str, required=True, help="Model .pth checkpoint path")
    parser.add_argument('--image_size', type=int, default=512, help="Image resize short side")
    parser.add_argument('--device', type=str, default="cuda", help="'cuda' or 'cpu'")
    parser.add_argument('--result_file', type=str, default="result.glb", help="Saved 3D file name")
    parser.add_argument('--min_conf_thr', type=float, default=1.5, help="3D confidence threshold")
    parser.add_argument('--optim_level', type=str, default='refine+depth', help="coarse, refine, refine+depth")
    parser.add_argument('--matching_conf_thr', type=float, default=0., help="Matching conf threshold")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)
    image_files = [os.path.join(args.input_dir, f) 
        for f in sorted(os.listdir(args.input_dir)) if f.lower().endswith(('.png','.jpg','.jpeg'))]
    assert len(image_files) >= 2, "Need at least two images."
    imgs = load_images(image_files, size=args.image_size)

    # load model
    from mast3r.model import AsymmetricMASt3R
    model = AsymmetricMASt3R.from_pretrained(args.model_name).to(args.device)

    # make pairs (complete graph: all pairs)
    pairs = make_pairs(imgs, scene_graph='complete', prefilter=None, symmetrize=True, sim_mat=None)

    # SfM: sparse global alignment (매칭->옵티마이즈->triangulation)
    cache_dir = os.path.join(args.output_dir, 'cache')
    os.makedirs(cache_dir, exist_ok=True)
    scene = sparse_global_alignment(
        image_files, pairs, cache_dir, model,
        device=args.device, opt_depth='depth' in args.optim_level,
        matching_conf_thr=args.matching_conf_thr, shared_intrinsics=False
    )

    # 3D pts, conf 가져오기
    pts3d, _, confs = to_numpy(scene.get_dense_pts3d())
    rgbimg = scene.imgs
    focals = scene.get_focals().cpu()
    cams2world = scene.get_im_poses().cpu()
    msk = to_numpy([c > args.min_conf_thr for c in confs])

    output_path = os.path.join(args.output_dir, args.result_file)
    save_trimesh_scene(output_path, rgbimg, pts3d, msk, focals, cams2world, as_pointcloud=True)
    print("[INFO] Done.")

if __name__ == '__main__':
    main()
