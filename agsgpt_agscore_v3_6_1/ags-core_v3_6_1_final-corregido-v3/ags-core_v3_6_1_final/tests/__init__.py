import os, sys
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_APP = os.path.join(_ROOT, 'app')
for _p in (_ROOT, _APP):
    if _p not in sys.path:
        sys.path.insert(0, _p)
