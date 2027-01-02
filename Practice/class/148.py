'''148. Implement custom resource management using __enter__ and __exit__ to support with statements.'''
class Filemanager:
    def __init__(self,name):
        self.name=name

    def __enter__(self):
        print("Opening resource")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing Resourece")

with Filemanager("data.txt") as fm:
    print("Working with", fm.name)