from PIL import Image 

MAZE = Image.open("media/maze.png")


def get_nodes():

    lines = [[] for line in range(MAZE.height)]

    pixel_number = 0

    for y in range(MAZE.height):
        for x in range(MAZE.width):

            if MAZE.getpixel((x, y)) == (255,255,255):
                lines[y].append("0")

            else:
                lines[y].append("x")

            pixel_number += 1

    nodes = []
    for y in range(MAZE.height):
        for x in range(MAZE.width):

            if (lines[y][x] == "0" and 
                ((y == 0 or y == MAZE.height - 1) or
                 (x == 0 or x == MAZE.width - 1) or
                 ((lines[y][x-1] == "0" or lines[y][x+1] == "0") and 
                  (lines[y-1][x] == "0" or lines[y+1][x] == "0")))):
                nodes.append([x, y])
                MAZE.putpixel((x, y), (255, 0, 0, 255))

    print("MAZE: ")
    for line in lines:
        for item in line:
            print(item, end=' ')
        print()
    
    print("\nEntry point at: " + str(nodes[0]))
    print("Exit point at: " + str(nodes[-1]) + "\n")

    return nodes


def connect_nodes(nodes):

    connected_nodes = []
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            x1, y1 = nodes[i]
            x2, y2 = nodes[j]

            # only check horizontally or vertically aligned nodes
            if x1 == x2 or y1 == y2:
                if is_clear(nodes[i], nodes[j], MAZE):
                    connected_nodes.append(f"{nodes[i]}-{nodes[j]}")

    print("CONNECTED NODES (node 1 - node 2):")
    for connected_node in connected_nodes:
        print(connected_node)

    print("\nNumber of connected nodes: " + str(len(connected_nodes)))
        

def is_clear(node1, node2, maze):

    x1, y1 = node1
    x2, y2 = node2

    if x1 == x2:

        if abs(y1 - y2) == 1:
            return True
        
        for y in range(min(y1, y2) + 1, max(y1, y2)):
            pixel = maze.getpixel((x1, y))
            if pixel != (255, 255, 255):
                return False
            
        return True

    if y1 == y2:

        if abs(x1 - x2) == 1:
            return True
        
        for x in range(min(x1, x2) + 1, max(x1, x2)):
            pixel = maze.getpixel((x, y1))
            if pixel != (255, 255, 255):
                return False
            
        return True

    return False


nodes = get_nodes()
connect_nodes(nodes)