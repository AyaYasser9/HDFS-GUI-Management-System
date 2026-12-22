import requests

from config.settings import (
    HDFS_WEB_URL,
    HDFS_USER
)


class HDFSClient:

    def __init__(self):
        self.base_url = HDFS_WEB_URL
        self.user = HDFS_USER

    def test_connection(self):

        try:
            response = requests.get(
                self.base_url,
                params={
                    "op": "LISTSTATUS",
                    "user.name": self.user
                },
                timeout=10
            )

            response.raise_for_status()

            return {
                "connected": True,
                "message": "HDFS connection successful"
            }

        except requests.exceptions.RequestException as error:

            return {
                "connected": False,
                "message": str(error)
            }

    def list_files(self, path="/"):

        try:
            response = requests.get(
                f"{self.base_url}{path}",
                params={
                    "op": "LISTSTATUS",
                    "user.name": self.user
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()
            files = data["FileStatuses"]["FileStatus"]

            return {
                "success": True,
                "files": files
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    def create_directory(self, path):

        try:
            response = requests.put(
                f"{self.base_url}{path}",
                params={
                    "op": "MKDIRS",
                    "user.name": self.user
                },
                timeout=10
            )

            response.raise_for_status()

            result = response.json()

            return {
                "success": result["boolean"],
                "message": "Directory created successfully"
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }

    def upload_file(self, local_path, hdfs_path):

        try:
            params = {
                "op": "CREATE",
                "user.name": self.user,
                "overwrite": "true"
            }

            response = requests.put(
                f"{self.base_url}{hdfs_path}",
                params=params,
                allow_redirects=False,
                timeout=10
            )

            if response.status_code != 307:
                response.raise_for_status()

                return {
                    "success": False,
                    "message": "Could not redirect to DataNode"
                }

            upload_url = response.headers["Location"]

            with open(local_path, "rb") as file:

                upload_response = requests.put(
                    upload_url,
                    data=file,
                    headers={
                        "Content-Type": "application/octet-stream"
                    },
                    timeout=60
                )

            upload_response.raise_for_status()

            return {
                "success": True,
                "message": "File uploaded successfully"
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }
