// src/api/v0/file/file.service.ts
import * as fileModel from "../../../models/file.model";
import redisClient from "../../../config/redis";

export interface FilesMetadata {
  fileNames: string[];
  fileUrls: string[];
  expirationDate: Date;
}

// export const getFileLocation = (file: Express.MulterS3.File): string => {
//   return file.location;
// };

export const processFileUploads = async (
  uuid: string,
  files: Express.MulterS3.File[]
): Promise<string> => {
  const fileNames:string[] = [];
  const fileUrls:string[] = [];

  files.forEach(file => {
    fileNames.push(file.originalname);
    fileUrls.push(file.location);
  });

  const expirationDate = new Date();
  expirationDate.setDate(expirationDate.getDate() + 3);
  const ttlInSeconds = Math.floor(
    (expirationDate.getTime() - Date.now()) / 1000
  );

  const redisFileMetadata: FilesMetadata = {
    fileNames: fileNames,
    fileUrls: fileUrls,
    expirationDate: expirationDate,
  };

  const redisKey = `file:${uuid}`;

  try {
    if (ttlInSeconds > 0) {
      await redisClient.setex(
        redisKey,
        ttlInSeconds,
        JSON.stringify(redisFileMetadata)
      );
      console.log(
        `Redis: File metadata saved for UUID: ${uuid}, TTL: ${ttlInSeconds}s`
      );
    } else {
      console.warn(
        `Redis: File with UUID ${uuid} has an invalid or expired TTL (${ttlInSeconds}s). Not saving to Redis.`
      );
    }

    const mysqlSuccess = await fileModel.createFilesRecord(
      uuid,
      fileUrls,
      expirationDate
    );
    if (!mysqlSuccess) {
      console.error("Error processing file upload");
      throw new Error("MySQL 파일 레코드 저장에 실패했습니다.");
    }
    console.log(`MySQL : File metadata backed up for UUID : ${uuid}`);

    return uuid;
  } catch (error) {
    console.error("Error processing file upload :", error);
    // 롤백 기능은 추가하지 않음 (요청 반영)
    throw new Error("파일 정보 데이터베이스 저장에 실패했습니다.");
  }
};

export const getFileUrlByUuid2 = async (
  uuid: string
): Promise<string | null> => {
  const fileRecord = await fileModel.getFilesRecordByUuid(uuid);
  return fileRecord ? fileRecord.file_url : null;
};

export const getAllFileUrlByUuid = async (
  uuid: string
): Promise<string[] | null> => {
  const redisKey = `file:${uuid}`;

  try {
    const redisData = await redisClient.get(redisKey);

    if (redisData) {
      console.log(`Redis: Files metadata found for UUID : ${uuid}`);
      const parsedData: FilesMetadata = JSON.parse(redisData);

      return parsedData.fileUrls;
    }

    return null;
  } catch (error) {
    console.error("Error retrieving file URL from Redis :", error);
    throw new Error("파일 정보 조회 중 오류가 발생했습니다.");
  }
};
