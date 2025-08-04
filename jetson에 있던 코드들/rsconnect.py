import pyrealsense2 as rs

# 리얼센스 context 생성
ctx = rs.context()
devices = ctx.devices

if len(devices) == 0:
    print("연결된 Intel RealSense 카메라가 없습니다.")
else:
    for i, device in enumerate(devices):
        name = device.get_info(rs.camera_info.name)
        serial = device.get_info(rs.camera_info.serial_number)
        print(f"카메라{i+1}: {name}, 시리얼넘버: {serial}")
