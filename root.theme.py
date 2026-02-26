# ~/flames.py
from powerline_shell.themes.default import DefaultColor

class Color(DefaultColor):
    USERNAME_FG = 52
    USERNAME_BG = 217
    USERNAME_ROOT_BG = 217

    HOME_SPECIAL_DISPLAY = True
    HOME_BG = 238
    HOME_FG = 224
    PATH_BG = 237
    PATH_FG = 224
    CWD_FG = 224
    SEPARATOR_FG = 240

    READONLY_BG = 160
    READONLY_FG = 254

    SSH_BG = 166
    SSH_FG = 254

    REPO_CLEAN_BG = 236
    REPO_CLEAN_FG = 253
    REPO_DIRTY_BG = 16
    REPO_DIRTY_FG = 160

    JOBS_FG = 39
    JOBS_BG = 238

    CMD_PASSED_BG = 157
    CMD_PASSED_FG = 22
    CMD_FAILED_BG = 217
    CMD_FAILED_FG = 52

    SVN_CHANGES_BG = 148
    SVN_CHANGES_FG = 22

    VIRTUAL_ENV_BG = 35
    VIRTUAL_ENV_FG = 00

