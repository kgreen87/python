class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self):
        """
        Initialize the TV with default settings.
        Power is off, muted is off, volume and channel start at their minimums.
        """
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self):
        """
        Toggle the power state of the TV.
        Turns the TV on if it's off, and off if it's on.
        """
        self.__status = not self.__status

    def mute(self):
        """
        Toggle the muted state when the TV is on.
        Has no effect if the TV is off.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self):
        """
        Increase the channel by one when the TV is on.
        Wrap back to the minimum channel after reaching the maximum.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self):
        """
        Decrease the channel by one when the TV is on.
        Wrap to the maximum channel when moving below the minimum.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self):
        """
        Increase the volume by one when the TV is on.
        Automatically unmute if muted.
        Stops increasing at the maximum volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self):
        """
        Decrease the volume by one when the TV is on.
        Automatically unmute if muted.
        Stops decreasing at the minimum volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self):
        """
        String representation of the TV state.
        Shows power, channel, and volume in readable format.
        """
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"