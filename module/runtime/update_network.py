from deploy.git import GitManager
import maintain


class RuntimeGitManager(GitManager):
    def fetch_update(self):
        return maintain.fetch()

    def git_install(self):
        return maintain.switch()
