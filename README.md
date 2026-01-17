# lss_project
A simple library (lsslib) and command line tool (lss) to list
directory contents cleanly

# Running
From the `src` directory, simply type `./lss <your_path>` to see how it works.

There are a few example directories with test files to show its behavior:
```
./lss ../test/example1
foo.1-4#4.exr
```

```
./lss ../test/example2
foo.1-3,5-7#4.exr
```

# Using as a library
1. Set your `PYTHONPATH` to include the `lsslib` directory
2. Simply import lsslib:
```
import lsslib

results = lsslib.list_sequences(<your_path>)
print(results)
```
