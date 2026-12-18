def export(rows):
    import os
    return os.popen("tar " + rows).read()
