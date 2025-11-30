def node_to_html(path, blob):
    with (open(path+blob[0]+".html", "w") as f):
        f.write(f"<html><head><title>{blob[0]}</title></head><body><a href='{blob[1]}'>Link 1</a><br/><a href='{blob[2]}.html'>Link 2</a></body></html>")

def print_tree(path, node):
    if len(node[1]) == 1:
        node_to_html(path, node)
    else:
        blob = (node[0],node[1][0],node[2][0])
        node_to_html(path, blob)
        print_tree(path, node[1])
        print_tree(path, node[2])

def gen_tree(root, depth):
    node = ()
    if depth <= 0:
        node = (root, root+"_left", root+"_right")
    else:
        node = (root, gen_tree(root+"_left", depth-1), gen_tree(root+"_right", depth-1))
    return node

tree = gen_tree("root", 5)
path = "C:/Users/Rose/Documents/Programming/Web Dev/josephTalbotStudent.github.io/"
print_tree(path, tree)
