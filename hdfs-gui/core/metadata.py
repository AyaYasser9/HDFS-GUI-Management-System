import requests

from config.settings import HDFS_WEB_URL, HDFS_USER


class HDFSMetadata:

    def __init__(self):
        self.base_url = HDFS_WEB_URL
        self.user = HDFS_USER

    def _url(self, path):
        return f"{self.base_url}{path}"

    def _params(self, operation):
        return {
            "op": operation,
            "user.name": self.user
        }

    # 1. Get complete file or directory metadata
    def get_metadata(self, path):

        try:
            response = requests.get(
                self._url(path),
                params=self._params("GETFILESTATUS"),
                timeout=15
            )

            response.raise_for_status()

            metadata = response.json()["FileStatus"]

            return {
                "success": True,
                "metadata": metadata
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 2. Get file size
    def get_file_size(self, path):

        result = self.get_metadata(path)

        if not result["success"]:
            return result

        return {
            "success": True,
            "size_bytes": result["metadata"]["length"]
        }

    # 3. Get file type
    def get_file_type(self, path):

        result = self.get_metadata(path)

        if not result["success"]:
            return result

        return {
            "success": True,
            "type": result["metadata"]["type"]
        }

    # 4. Get last modified time
    def get_last_modified(self, path):

        result = self.get_metadata(path)

        if not result["success"]:
            return result

        timestamp = result["metadata"]["modificationTime"]

        return {
            "success": True,
            "modification_time": timestamp
        }

    # 5. Get replication factor
    def get_replication(self, path):

        result = self.get_metadata(path)

        if not result["success"]:
            return result

        return {
            "success": True,
            "replication": result["metadata"]["replication"]
        }

    # 6. Get block size
    def get_block_size(self, path):

        result = self.get_metadata(path)

        if not result["success"]:
            return result

        return {
            "success": True,
            "block_size": result["metadata"]["blockSize"]
        }

    # 7. Get content summary
    def get_content_summary(self, path):

        try:
            response = requests.get(
                self._url(path),
                params=self._params("GETCONTENTSUMMARY"),
                timeout=30
            )

            response.raise_for_status()

            summary = response.json()["ContentSummary"]

            return {
                "success": True,
                "summary": summary
            }

        except Exception as error:
            return {"success": False, "message": str(error)}