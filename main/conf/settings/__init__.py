import sys
from decouple import config


DJANGO_ENV = config('DJANGO_ENV', default='dev')
print(f'\n[+] Current Running Environment: {DJANGO_ENV}\n')

if DJANGO_ENV == 'dev':
    from .dev import *
elif DJANGO_ENV == 'prod':
    from .prod import *
else:
    print('=> '*10)
    print('[-] Invalid Environment Name.')
    print('=> '*10)
    sys.exit(0)
