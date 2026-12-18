def run(cmd):
    import os
    return os.popen("git " + cmd).read()
