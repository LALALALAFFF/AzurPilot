import os
from deploy.config import DeployConfig
from deploy.logger import logger
from deploy.utils import cached_property


class GitManager(DeployConfig):
    @cached_property
    def git(self):
        """获取 Git 可执行文件路径。

        Returns:
            str: Git 可执行文件绝对路径或回退命令 'git'。
        """
        exe = self.filepath('GitExecutable')
        if os.path.exists(exe):
            return exe

        logger.warning(f'GitExecutable: {exe} does not exist, use `git` instead')
        return 'git'

    def git_install(self):
        """Deployment is always local. Updates require a separate explicit action."""
        logger.info('Local checkout: automatic updates disabled')
