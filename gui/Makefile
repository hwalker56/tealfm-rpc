CC=python -m nuitka
ARCH_FLAGS?=

all:
	pyside6-project build pyproject.toml
	$(CC) --show-progress --assume-yes-for-downloads teal.rpc.py $(ARCH_FLAGS) -o teal.rpc

clean:
	rm teal.rpc
	rm -rd teal.rpc.build/
	rm -rd teal.rpc.dist/
	rm -rd teal.rpc.onefile-build/