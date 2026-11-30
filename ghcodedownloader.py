import os
import sys
import traceback
from logger.downloadlogger import Logger
from downloader.gitdownloader import GitDownloader
from helpers import print_usage, read_file_in_lines
from config import GitHubAuthToken, dataFolderPath, gitExecutablePath, verbose

# Initialize all required objects
lg = Logger(verbose)
gd = GitDownloader(gitExecutablePath, lg, GitHubAuthToken)

def create_folder_if_it_does_not_exist(foldername):
	if not os.path.exists(foldername):
		os.makedirs(foldername)

def download_repo_code(repo_address):
	"""
	Clones (or pulls, if already cloned) the source code of a repository given its GitHub URL.

	It only ever touches the filesystem (no GitHub API calls, so it is not subject to the GitHub
	rate limits), which lets it run at the same time as alparet-github-repo-downloader against the
	same repo list without either one blocking the other.

	Already-cloned repositories (a .git folder exists) are git-pulled instead of re-cloned.

	:param repo_address: the URL of the repository of which the source code is downloaded.
	"""
	repo_name = '_'.join(repo_address.split('/')[-2:])
	git_repo_path = os.path.join(dataFolderPath, repo_name, "sourcecode")

	lg.log_action("Retrieving source code of " + repo_name)
	try:
		create_folder_if_it_does_not_exist(os.path.join(dataFolderPath, repo_name))
		create_folder_if_it_does_not_exist(git_repo_path)
		if gd.git_repo_exists(git_repo_path):
			lg.log_action("Repo already cloned. Pulling latest changes...")
			gd.git_pull(git_repo_path)
		else:
			lg.log_action("Cloning repo for the first time...")
			gd.git_clone(repo_address, git_repo_path)
		lg.log_action("Done with " + repo_name)
	except Exception:
		# Catch and print any exception, but keep going with the rest of the repos in the list
		# (one broken/unreachable repo shouldn't stop the whole batch).
		print(traceback.format_exc())

if __name__ == "__main__":
	if ((not sys.argv) or len(sys.argv) <= 1):
		print_usage()
	elif(sys.argv[1].startswith("https://github.com")):
		download_repo_code(sys.argv[1])
	elif(os.path.exists(sys.argv[1])):
		repos = read_file_in_lines(sys.argv[1])
		for repo in repos:
			download_repo_code(repo)
	else:
		print_usage()
