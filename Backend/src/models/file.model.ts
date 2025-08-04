import { RowDataPacket, ResultSetHeader } from "mysql2/promise";
import pool from "../config/db";

export interface FilesRecord extends RowDataPacket {
  uuid: string;
  file_0_url: string;
  file_1_url: string;
  file_2_url: string;
  file_3_url: string;
  file_4_url: string;
  created_at: Date;
  expiration_date: Date;
}

export const createFilesRecord = async (
  uuid: string,
  fileUrls: string[],
  expiration_date: Date
): Promise<boolean> => {
  try {
    const urls = new Array(5).fill(null);
    fileUrls.forEach((url, index) => {
      if (index < 5) urls[index] = url;
    });

    const [result] = await pool.execute<ResultSetHeader>(
      `INSERT INTO files (
        uuid,
        file_0_url,
        file_1_url,
        file_2_url,
        file_3_url,
        file_4_url,
        created_at,
        expiration_date
        ) VALUES (?, ?, ?, ?, ?, ?, NOW(), ?)`,
      [uuid, ...urls, expiration_date]
    );
    return result.affectedRows > 0;
  } catch (error) {
    console.error("Error creating file record :", error);
    throw new Error("파일 레코드 저장 중 오류가 발생했습니다.");
  }
};

export const getFilesRecordByUuid = async (
  uuid: string
): Promise<FilesRecord | null> => {
  try {
    const [rows] = await pool.execute<FilesRecord[]>(
      `SELECT 
        uuid,
        file_0_url,
        file_1_url,
        file_2_url,
        file_3_url,
        file_4_url,
        created_at,
        expiration_date FROM files WHERE uuid = ?`,
      [uuid]
    );
    return rows.length > 0 ? rows[0] : null;
  } catch (error) {
    console.error("Error fetching file record by UUID :", error);
    throw new Error("파일 레코드 조회 중 오류가 발생했습니다.");
  }
};
