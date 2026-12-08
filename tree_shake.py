import subprocess
import os

env = os.environ.copy()

sources_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "components/wasm-opt-sys/sources.txt")

open(sources_path, "w").writelines([])

subprocess.run(
    ["cargo", "build"],
    stderr=subprocess.DEVNULL,
)
subprocess.run(
    ["cargo", "build"],
    check=True,
    stderr=subprocess.DEVNULL,
)

sources_all = list(map(str.strip, open(sources_path).readlines()))

dirty = sources_all.copy()
needed = []
unneeded = []

while len(dirty) != 0:
    print(len(dirty), len(needed), len(unneeded))
    to_try = dirty.pop()

    open(sources_path, "w").writelines(map(lambda line: line + "\n", needed + dirty) )

    result = subprocess.run(
        ["cargo", "build"],
        env=env,
        check=False,
        stderr=subprocess.DEVNULL,
    )

    if result.returncode:
        needed.append(to_try)
    else:
        dirty = needed + dirty
        needed = []
        unneeded.append(to_try)

print(sources_all)