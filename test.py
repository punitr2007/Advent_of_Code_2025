data = """3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""
divisions = data.split('\n\n') 
print(divisions)
ranges = divisions[0].splitlines()
id = divisions[1].splitlines()
print(ranges)
print(id)
