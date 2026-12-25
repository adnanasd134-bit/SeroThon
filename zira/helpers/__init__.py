from . import fonts
from .aiohttp_helper import AioHttp
from .utils import *

flag = True
_install_check = 0
while flag:
    try:
        from .chatbot import *
        from .functions import *
        from .memefyhelpers import *
        from .progress import *
        from .qhelper import process
        from .tools import *
        from .utils import _zedtools, _zedutils

        break
    except ModuleNotFoundError as e:
        install_pip(e.name)
        _install_check += 1
        if _install_check > 5:
            break
def time_formatter(milliseconds: int) -> str:
    seconds, milliseconds = divmod(int(milliseconds), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    tmp = (
        ((str(days) + " يوم، ") if days else "")
        + ((str(hours) + " ساعة، ") if hours else "")
        + ((str(minutes) + " دقيقة، ") if minutes else "")
        + ((str(seconds) + " ثانية، ") if seconds else "")
    )
    return tmp[:-2] if tmp else "0 ثانية"
