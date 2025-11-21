import pytest
from television import Television

def test_init():
    tv = Television()
    assert str(tv) == "Power = False, Channel = 0, Volume = 0"

def test_power():
    tv = Television()
    tv.power()
    assert "True" in str(tv)
    tv.power()
    assert "False" in str(tv)

def test_mute():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"
	
    tv.mute()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"

def test_channel_up():
    tv = Television()
    tv.power()
    tv.channel_up()
    assert "Channel = 1" in str(tv)

    tv.__dict__["_Television__channel"] = Television.MAX_CHANNEL
    tv.channel_up()
    assert "Channel = 0" in str(tv)

def test_channel_down():
    tv = Television()
    tv.power()
    tv.channel_down()  
    assert "Channel = 3" in str(tv)

def test_volume_up():
    tv = Television()
    tv.power()
    tv.volume_up()
    assert "Volume = 1" in str(tv)

    tv.volume_up()
    assert "Volume = 2" in str(tv)

    tv.volume_up()
    assert "Volume = 2" in str(tv)

def test_volume_down():
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()

    tv.volume_down()
    assert "Volume = 1" in str(tv)

    tv.volume_down()
    tv.volume_down()
    assert "Volume = 0" in str(tv)