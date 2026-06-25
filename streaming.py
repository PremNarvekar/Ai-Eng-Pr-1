import time 

def stream_text(text):
    for char in text:
         
        
        time.sleep(0.02)
        yield char