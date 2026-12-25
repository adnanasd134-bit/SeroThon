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
