'''Generate a secure random integer between a range using Python's secrets module.'''

import secrets

val=secrets.randbelow(80)
print(val)