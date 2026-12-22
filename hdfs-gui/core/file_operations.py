import os
import requests

from config.settings import HDFS_WEB_URL, HDFS_USER


class FileOperations:

    def __init__(self):
        self.base_url = HDFS_WEB_URL
        self.user = HDFS_USER

    # Build URL
    def _url(self, path):
        return f"{self.base_url}{path}"

    # Build Parameters
    def _params(self, operation, **kwargs):
        return {
            "op": operation,
            "user.name": self.user,
            **kwargs
        }

    # Create File
    def create_file(self, path, content=""):

        try:
            if isinstance(content, str):
                content = content.encode("utf-8")

            response = requests.put(
                self._url(path),
                params=self._params(
                    "CREATE",
                    overwrite="true"
                ),
                allow_redirects=False,
                timeout=15
            )

            if response.status_code != 307:
                response.raise_for_status()
                raise Exception("Could not redirect to DataNode")

            upload_url = response.headers["Location"]

            upload_response = requests.put(
                upload_url,
                data=content,
                headers={
                    "Content-Type": "application/octet-stream"
                },
                timeout=120
            )

            upload_response.raise_for_status()

            return {
                "success": True,
                "message": "File created successfully"
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Upload File
    def upload_file(self, local_path, hdfs_path):

        try:

            if not os.path.isfile(local_path):
                raise FileNotFoundError(
                    "Local file does not exist"
                )

            response = requests.put(
                self._url(hdfs_path),
                params=self._params(
                    "CREATE",
                    overwrite="true"
                ),
                allow_redirects=False,
                timeout=30
            )

            if response.status_code != 307:
                response.raise_for_status()
                raise Exception("Could not redirect to DataNode")

            upload_url = response.headers["Location"]

            with open(local_path, "rb") as file:

                upload_response = requests.put(
                    upload_url,
                    data=file,
                    headers={
                        "Content-Type": "application/octet-stream"
                    },
                    timeout=300
                )

            upload_response.raise_for_status()

            return {
                "success": True,
                "message": (
                    f"File uploaded successfully: "
                    f"{os.path.basename(local_path)}"
                )
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Read File As Bytes
    def _read_file_bytes(self, path):

        response = requests.get(
            self._url(path),
            params=self._params("OPEN"),
            timeout=120
        )

        response.raise_for_status()

        return response.content

    # Delete File
    def delete_file(self, path):

        try:

            response = requests.delete(
                self._url(path),
                params=self._params(
                    "DELETE",
                    recursive="false"
                ),
                timeout=15
            )

            response.raise_for_status()

            success = response.json().get(
                "boolean",
                False
            )

            return {
                "success": success,
                "message": (
                    "File deleted successfully"
                    if success else "Delete operation failed"
                )
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Rename File
    def rename_file(self, source_path, destination_path):

        try:

            response = requests.put(
                self._url(source_path),
                params=self._params(
                    "RENAME",
                    destination=destination_path
                ),
                timeout=30
            )

            response.raise_for_status()

            success = response.json().get(
                "boolean",
                False
            )

            return {
                "success": success,
                "message": (
                    "File renamed successfully"
                    if success else "Rename operation failed"
                )
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Copy File
    def copy_file(self, source_path, destination_path):

        try:

            # Read original file as binary
            content = self._read_file_bytes(source_path)

            # Create destination file with original bytes
            return self.create_file(
                destination_path,
                content
            )

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Move File
    def move_file(self, source_path, destination_path):

        return self.rename_file(
            source_path,
            destination_path
        )

    # Download File
    def download_file(self, hdfs_path, local_path):

        try:

            response = requests.get(
                self._url(hdfs_path),
                params=self._params("OPEN"),
                timeout=120
            )

            response.raise_for_status()

            directory = os.path.dirname(
                os.path.abspath(local_path)
            )

            os.makedirs(
                directory,
                exist_ok=True
            )

            with open(local_path, "wb") as file:

                file.write(response.content)

            return {
                "success": True,
                "message": "File downloaded successfully"
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Read File
    def read_file(self, path):

        try:

            content = self._read_file_bytes(path)

            return {
                "success": True,
                "content": content.decode(
                    "utf-8",
                    errors="replace"
                )
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Append Content
    def append_to_file(self, path, content):

        try:

            if isinstance(content, str):
                content = content.encode("utf-8")

            response = requests.post(
                self._url(path),
                params=self._params("APPEND"),
                allow_redirects=False,
                timeout=30
            )

            if response.status_code != 307:
                response.raise_for_status()
                raise Exception("Could not redirect to DataNode")

            upload_response = requests.post(
                response.headers["Location"],
                data=content,
                headers={
                    "Content-Type": "application/octet-stream"
                },
                timeout=120
            )

            upload_response.raise_for_status()

            return {
                "success": True,
                "message": "Content appended successfully"
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Truncate File
    def truncate_file(self, path, new_length=0):

        try:

            response = requests.post(
                self._url(path),
                params=self._params(
                    "TRUNCATE",
                    newlength=new_length
                ),
                timeout=30
            )

            response.raise_for_status()

            result = response.json().get(
                "boolean",
                False
            )

            return {
                "success": result,
                "message": (
                    "Truncate completed"
                    if result
                    else "Truncate is pending; check file status later"
                )
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    # Check File Exists
    def file_exists(self, path):

        try:

            response = requests.get(
                self._url(path),
                params=self._params("GETFILESTATUS"),
                timeout=15
            )

            if response.status_code == 404:

                return {
                    "success": True,
                    "exists": False
                }

            response.raise_for_status()

            return {
                "success": True,
                "exists": True
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }