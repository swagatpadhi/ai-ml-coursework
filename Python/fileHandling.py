
p = open('/Users/swagatpadhi/Desktop/PythonFileHanding.txt')
print(p.read())

# q = open("batman.txt", 'w')
# q.write("Batman is great!")
# q.close()

q = open("batman.txt", 'a')
q.write("Bruce Wayne is Batman.")
q.close()
