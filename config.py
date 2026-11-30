"""Settings of the downloader, read from the environment and the .env file next to this file (see .env.example)."""
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), interpolate=False)


def _str(name, default=""):
	return os.environ.get(name, default)


def _int(name, default):
	return int(os.environ.get(name, default))


def _bool(name, default):
	return os.environ.get(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


def _list(name, default):
	return [x.strip() for x in os.environ.get(name, ",".join(default)).split(",") if x.strip()]


GitHubAuthToken = _str('GITHUB_AUTH_TOKEN')
gitExecutablePath = _str('GIT_EXECUTABLE_PATH', 'git')
include_private_repos = _bool('INCLUDE_PRIVATE_REPOS', False)
verbose = _int('VERBOSE', 1)
dataFolderPath = _str('DATA_FOLDER_PATH', 'F:\\alparet-dataset\\alparet-github-code')
