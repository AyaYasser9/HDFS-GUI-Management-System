import requests

from config.settings import HDFS_WEB_URL, HDFS_USER


class DirectoryOperations:

    def __init__(self):
        self.base_url = HDFS_WEB_URL
        self.user = HDFS_USER

    def _url(self, path):
        return f"{self.base_url}{path}"

    def _params(self, operation, **kwargs):
        return {
            "op": operation,
            "user.name": self.user,
            **kwargs
        }

    # 1. Create Directory
    def create_directory(self, path):

        try:
            response = requests.put(
                self._url(path),
                params=self._params("MKDIRS"),
                timeout=15
            )

            response.raise_for_status()

            success = response.json().get("boolean", False)

            return {
                "success": success,
                "message": "Directory created successfully"
                if success else "Directory creation failed"
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 2. Delete Directory
    def delete_directory(self, path, recursive=False):
     try:
        response = requests.delete(
            self._url(path),
            params=self._params(
                "DELETE",
                recursive=str(recursive).lower()
            ),
            timeout=30
        )

        if not response.ok:
            return {
                "success": False,
                "message": (
                    f"HTTP {response.status_code}: "
                    f"{response.text}"
                )
            }

        success = response.json().get("boolean", False)

        return {
            "success": success,
            "message": "Directory deleted successfully"
            if success else "Directory deletion failed"
        }

     except requests.RequestException as error:
        return {"success": False, "message": str(error)}

    # 3. Rename Directory
    def rename_directory(self, source_path, destination_path):

        try:
            response = requests.put(
                self._url(source_path),
                params=self._params(
                    "RENAME",
                    destination=destination_path
                ),
                timeout=15
            )

            response.raise_for_status()

            success = response.json().get("boolean", False)

            return {
                "success": success,
                "message": "Directory renamed successfully"
                if success else "Directory rename failed"
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 4. List Directory Contents
    def list_directory(self, path="/"):

        try:
            response = requests.get(
                self._url(path),
                params=self._params("LISTSTATUS"),
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            entries = data.get(
                "FileStatuses", {}
            ).get("FileStatus", [])

            return {
                "success": True,
                "entries": entries
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 5. Check Directory Exists
    def directory_exists(self, path):

        try:
            response = requests.get(
                self._url(path),
                params=self._params("GETFILESTATUS"),
                timeout=15
            )

            if response.status_code == 404:
                return {
                    "success": True,
                    "exists": False,
                    "is_directory": False
                }

            response.raise_for_status()

            file_status = response.json()["FileStatus"]
            is_directory = file_status.get("type") == "DIRECTORY"

            return {
                "success": True,
                "exists": True,
                "is_directory": is_directory
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 6. Get Directory Size
    def get_directory_size(self, path):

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
                "size_bytes": summary["length"],
                "space_consumed": summary["spaceConsumed"]
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 7. Get Directory Content Summary
    def get_directory_summary(self, path):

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
                "file_count": summary["fileCount"],
                "directory_count": summary["directoryCount"],
                "length": summary["length"],
                "space_consumed": summary["spaceConsumed"],
                "quota": summary["quota"],
                "space_quota": summary["spaceQuota"]
            }

        except Exception as error:
            return {"success": False, "message": str(error)}

    # 8. Recursive Directory Listing
    def recursive_list(self, path="/"):

        try:
            result = self.list_directory(path)

            if not result["success"]:
                return result

            all_entries = []

            for entry in result["entries"]:

                name = entry["pathSuffix"]

                if path == "/":
                    full_path = f"/{name}"
                else:
                    full_path = f"{path.rstrip('/')}/{name}"

                item = {
                    "name": name,
                    "path": full_path,
                    "type": entry["type"],
                    "length": entry["length"]
                }

                all_entries.append(item)

                if entry["type"] == "DIRECTORY":

                    child_result = self.recursive_list(full_path)

                    if not child_result["success"]:
                        return child_result

                    all_entries.extend(child_result["entries"])

            return {
                "success": True,
                "entries": all_entries
            }

        except Exception as error:
            return {"success": False, "message": str(error)}