import enum


class Shell(enum.Enum):

    LIVE = 1
    BLANK = 0


class Shotgun:

    shells: list[Shell]

    def reload(self):
        pass
