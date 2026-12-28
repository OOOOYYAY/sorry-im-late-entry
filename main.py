import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as fh:
    fh.write("Sorry I'm late — my alarm clock unionized, and negotiations ran long.")
