import asyncio 
from functools import wraps


def retry(attempts):
    def decorator(func):

        @wraps(func)
        async def wrapper(*args, **kwargs):

           last_exception = None


           for attempt in range(1, attempts + 1):
               try:
              
                  return await func(*args, **kwargs)
               except Exception as e:

                   last_exception = e

                   print(
                       f"Attemp {attempt} failed: {e}"
                   )


                   await asyncio.sleep(2)

           raise last_exception 
    
        return wrapper 

    return decorator
