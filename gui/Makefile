CC=python -m nuitka
ARCH_FLAGS?=

all:
	$(CC) --show-progress --assume-yes-for-downloads --python-flag="-m" src/tealfm_rpc $(ARCH_FLAGS) -o teal.rpc

clean:
	rm teal.rpc
	rm -rd tealfm-rpc.build/
	rm -rd tealfm-rpc.dist/
	rm -rd tealfm-rpc.onefile-build/