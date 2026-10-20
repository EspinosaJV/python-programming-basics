# PYTHON STACKS, QUEUES, AND PRIORITY QUEUES IN PRACTICE

# LEARNING ABOUT THE TYPES OF QUEUES
# abstract data type representing a sequence of elements arranged according to a set of rules

# FIFO - FIRST IN FIRST OUT
# elements are processed in a first come - first serve basis
# a new element is inputted through the tail of the queue, and when the oldest element leaves its through the end - and all other newer elements shift by one position towards the head
# ENQUEUE OPERATION - adding ane element to the FIFO queue
# DEQUEUE OPERATION - removing or retrieving an element from the queue

# BOUNDED QUEUE CAN HELP KEEP SCARCE RESOURCES UNDER CONTROL BY:
# irreversibly rejecting elements that don't fit
# overwriting the oldest element in the queue

# QUEUES when they have a set capacity - they cannot take in any more new elements if this capacity is filled - likewise, if they open up, they will start taking in new elements again
# QUEUES however - can actually still take in new elements even if they are maximum capacity - and this is by forcefully discarding thje oldest element in the head


# STACK / LAST - IN FIRST OUT
# a stack is a more specialized queue which is also known as a LIFO queue and makes use of a top of the stack - elements can only enter in and exit through the top of the stack

# DEQUE - DOUBLE ENDED QUEUE
# allows you to enqueue or dequeue elements from both ends in constant time at any given moment
# a dequeue can work as a FIFO or LIFO queue

# in an unbounded double ended queue - elements are able to join and leave the queue from wherever it wishes to
# most deques support 2 additional operations called rotate left & rotate right which shift elements in one direction or another through a circular fashion ( when rotated right, first element becomes last, when rotated left, last element becomes first )

# PRIORITY QUEUE - SORTED FROM HIGH TO LOW
# basically a standard queue but each element has an assigned priority value which helps determine its order in terms of what elements has higher priority value than the other # for this with equal priority values, 
# for priority queue - you want to make sure that the data type for priority values are actually comparable, integers and timestamps for example are fine but not complex numbers

# IMPLEMENTING QUEUES IN PYTHON

# BUILDING A QUEUE DATA TYPE

from collections import deque

class Queue:
    def __init__(self):
        self._elements = deque() # wraps this instance 

    def enqueue(self, element):
        self._elements.append(element)

    def dequeue(self):
        return self._elements.popleft()

# THIS SHOULD BE ABLE TO WORK - IF YOU ARE TO IMPLEMENT THROUGH IMPORTING IT INTO A DIFFERENT FILE FOR EXAMPLE:

from queues import Queue

fifo = Queue() 
fifo.enqueue("1st")
fifo.enqueue("2nd")
fifo.enqueue("3rd")

fifo.dequeue()
# outputs 1st
fifo.dequeue()
# outputs 2nd
fifo.dequeue()
# outputs 3rd

# we can also update or improve the class by making it iterable & able to report its length & optionally accept initial elements

from collections import deque

class Queue:
    def __init__(self, *elements):
        self._elements = deque(elements)

    def __len__(self):
        return len(self._elements)

    def __iter__(self): # example of a generator iterator which yields elements lazily, this also causes the custom queue to reduce its size by dequeueing elements from itself as it is being iterated
        while len(self) > 0:
            yield self.dequeue()

    def enqueue(self, element):
        self._elements.append(element)

    def dequeue(self):
        return self._elements.popleft()

# BUILDING A STACK DATA TYPE

class Stack(Queue):
    def dequeue(self):
        return self._elements.pop() # this makes it so that we pop elements from the same end of the queue that they are pushed into from before - the way a stack is meant to be

from queues import Stack

lifo = Stack("1st", "2nd", "3rd")
for element in lifo:
    print(element)

# when it comes to one-off scripts, you can get away with using a plain old Python list

lifo = []

lifo.append("1st")
lifo.append("2nd")
lifo.append("3rd")

lifo.pop() # this outputs 3rd
lifo.pop() # this outputs 2nd
lifo.pop() # this outputs 1st

# REPRESENTING PRIORITY QUEUES WITH A HEAP
# there are many ways to implement a priority queue, such as:
# an unordered list of elements and their priorities which you search through everytime before dequeuing the element with the highest priority
# an ordered list of elements and their priorities which you then sort every time you enqueue a new element
# an ordered list of elements and their priorities, which you keep sorted by finding the right spot for a new element using binary search
# a binary tree that maintains the heap invariant after the enqueue and dequeue operations

# think of priority queue as a list that needs to be sorted everytime a new element arrives so that the last element is already the one with the highest priority value - or just find the element with the highest priority value using the linear search algorithm

# Python has the heapq module - provides a few function that can turn a regular list into a heap for efficient manipulation, these are heapq.heappush() and heapq.heappop()

# pushing a new element onto a non-empty heap means it will end up in the right spot maintaining the heap invariant but does not necessarily mean that the resulting elements will be sorted

from heapq import heappush

fruits = []
heappush(fruits, "orange")
heappush(fruits, "apple")
heappush(fruits, "banana")

print(fruits) # comparing the first letters, orange and banana are greater than apple, making apple the smallest element, orange and banana however are side by side but because they are both children, their value does not matter because the structure of a heap is a TREE

# heaps are always either min-heap (smallest element first) or max-heap (highest element first) and sorted accordingly - by default Python heaps are min heaps meaning the first element is the smallest value and is then ascending order

# when you pop an element from a heap - you will always get the first element while the remaining elements are shuffled a bit

from heapq import heappop

heappop(fruits) # this output 'apple'

print(fruits) # ['banana', 'orange'] - in this case, banana and orange swapped places to ensure the first element continues to be the smallest

# the way Python compares 2 string objects by value - it looks at their characters pairwise from left to right and checks each pair one by one - character wiht a lower Unicode code point is considered smaller - resolving the word order

# Heap compares elements by values rather than by their priority - so for this, you can leverage Python's tuple comparison which takes into account the tuple's components, looking from left to right until outcome is known

person1 = ("John", "Brown", 42)
person2 = ("John", "Doe", 42)
person3 = ("John", "Doe", 24)

person1 < person2 # this outputs True
person2 < person3 # this outputs False

# BUILDING A PRIORITY QUEUE DATA TYPE

from collections import deque
from heapq import heappop, heappush

# ...

class PriorityQueue:
    def __init__(self):
        self._elements = []

    def enqueue_with_priority(self, priority, value): # this takes advantage of how Python compares tuples wherein the first value or element in the tuple is the basis for comparison, in thsi case its the priority
        heappush(self._elements, (priority, value))

    def dequeue(self):
        return heappop(self._elements)

# THERE ARE SOME PROBLEMS HOWEVER WHEN YOU DO ACTUALLY TRY TO USE IT

from queues import PriorityQueue

CRITICAL = 3
IMPORTANT = 2
NEUTRAL = 1

messages = PriorityQueue()
messages.enqueue_with_priority(IMPORTANT, "Windshield wipers turned on")
messages.enqueue_with_priority(NEUTRAL, "Radio station tuned in")
messages.enqueue_with_priority(CRITICAL, "Brake pedal depressed")
messages.enqueue_with_priority(IMPORTANT, "Hazard lights turned on")

messages.dequeue() # this outputs (1, 'Radio station tuned in')

# The reason why the first to dequeue is of value 1 or NEUTRAL, it is because Python's heap is a MIN HEAP wherein the first element is always the lowest value, a way to fix this is by making the priority a NEGATIVE NUMBER so the highest one becomes the lowest instead,

class PriorityQueue:
    def __init__(self):
        self._elements = []

    def enqueue_with_priority(self, priority, value):
        heappush(self._elements, (-priority, value)) # this allows us to push critical messages ahead of important and neutral ones

    def dequeue(self):
        return heappop(self._elements)[1] # we will be able to unpack the value from the tuple by accessing the second component located at index 1 using the square bracket syntax

# NOW IF YOU TRY TO DEQUEUE, HERE IS WHAT APPEARS:

print(messages.dequeue()) # this outputs 'Brake pedal depressed'
print(messages.dequeue()) # this outputs 'Hazard lights turned on'
print(messages.dequeue()) # this outputs 'Windshield wipers turned on'
print(messages.dequeue()) # this outputs 'Radio station tuned in'

# HANDLING CORNER CASES IN YOUR PRIORITY QUEUE
# issue here is that it violates the sort stability when comparing elements with equal priorities - it did not follow the standard of them being sorted by their insertion order because when it coems to tuple comparisons - if the first value is equal, then it comapres the second value inside of the tuple
# another problem is that tuple comparisons would completely break if we tried to enqueue an element that does not support any comparison operators

from dataclasses import dataclass

@dataclass
class Message:
    event: str

wipers = Message("Windshield wipers turned on")
hazard_lights = Message("Hazard lights turned on")

wipers < hazard_lights # this will output a TypeError because custom classes cannot be compared with to each other, in this case you have to tell Python how to perform the comparison process

# AS LONG AS YOU ENQUEUE MESSAGES WITH DIFF. PRIORITIES - PYTHON WONT COMPARE BY VALUE:

messages = PriorityQueue()
messages.enqueue_with_priority(CRITICAL, wipers)
messages.enqueue_with_priority(IMPORTANT, hazard_lights) # in this case, even though wipers & hazard lights are classes, because CRITICAL and IMPROTANT are also provided, the comparison is only on them

# ERORR will happen however if you enqueue 2 of the same important messages for example - as the comparison will then fall to 2nd value which are message class objects which cannot be compared

# a fix to this which would help resolve sort instability as well as broken tuple comparison would be to introduce a 3rd element that is comparable, this case a time of arrival

# a good implementation of this using the count() iterator would be:

from collections import deque
from heapq import heappop, heappush
from itertools import count

# ...

class PriorityQueue:
    def __init__(self):
        self._elements = []
        self._counter = count() # counter increments everytime a new PriorityQueue instance is made - counter also increments so if a new value is enqueued, earlier one is taken precedence because it was enqueued with a smaller counter

    def enqueue_with_priority(self, priority, value):
        element = (-priority, next(self.counter), value)
        heappush(self._elements, element)

    def dequeue(self):
        return heappop(self._elements)[-1] # basically means we only want to output the value of the tuple, -1 just to be safe
    
# REFACTORING THE CODE USING A MIXIN CLASS

class IterableMixin:
    def __len__(self):
        return len(self._elements)

    def __iter__(self):
        while len(self) > 0:
            yield self.dequeue()

class Queue(IterableMixin):
    # ...

class Stack(Queue):
    # ...

class PriorityQueue(IterableMixin):
    # ...

# COMPLETE SOURCE CODE FOR THE QUEUES

from collections import deque
from heapq import heappop, heappush
from itertools import count

class IterableMixin:
    def __len__(self):
        return len(self._elements)

    def __iter__(self):
        while len(self) > 0:
            yield self.dequeue()

class Queue(IterableMixin):
    def __init__(self, *elements):
        self._elements = deque(elements)

    def enqueue(self, elements):
        self._elements.append(element)

    def dequeue(self):
        return self._elements.popleft()

class Stack(Queue):
    def dequeue(self):
        return self._elements.pop()

class PriorityQueue(IterableMixin):
    def __init__(self):
        self._elements = []
        self._counter = count()

    def enqueue_with_priority(self, priority, value):
        element = (-priority, next(self._counter), value)
        heappush(self._elements, element)

    def dequeue(self):
        return heappop(self._elements)[-1]

# USING QUEUES IN PRACTICE

# OBJECT REPRESENTATION OF THE CITIES AND ROADS

import networkx as nx
print(nx.nx_agraph.read_dot("roadmap.dot"))
# Multigraph named 'Cities in the United Kingdom' with 70 nodes and 137 edges

# pygraphviz is a bit challenging to install on some operating systems but its the fastest and most compliant with the DOT format's advanced features

import networkx as nx
graph = nx.nx_agraph.read_dot("roadmap.dot")
graph.nodes["london"]
{'country': 'England',
 'latitude': '51.507222',
 'longitude': '-0.1275',
 'pos': '80,21!',
 'xlabel': 'City of London',
 'year': 0}

from typing import NamedTuple

class City(NamedTuple):
    name: str
    country: str
    year: int | None
    latitude: float
    longitude: float

    @classmethod
    def from_dict(cls, attrs):
        return cls(
            name=attrs["xlabel"],
            country=attrs["country"],
            year=int(attrs["year"]) or None,
            latitude=float(attrs["latitude"]),
            longitude=float(attrs["longitude"]),
        )

# it is required by networkx that a named tuple is extended to ensure that node objects are hashable

import networkx as nx

# ...

def load_graph(filename, node_factory):
    graph = nx.nx_agraph.read_dot(filename)
    nodes = {
        name: node_factory(attributes)
        for name, attributes in graph.nodes(data=True)
    }
    return nodes, nx.Graph(
        (nodes[name1], nodes[name2], weights)
        for name1, name2, weights in graph.edges(data=True)
    )

from graph import City, load_graph

nodes, graph = load_graph("roadmap.dot", City.from_dict)

print(nodes["london"])
print(graph)

for neighbor in graph.neighbors(nodes["london"]):
    print(neighbor.name)

# to be able to include the weights with each node, then access the node using the square bracket syntax:
for neighbor, weights in graph[nodes["london"]].items():
    print(weights["distance"], neighbor.name)

# neighbors are always listed in same order in which they are defined in the DOT file - to be sorted by one or more weights, use the following code snippet:
def sort_by(neighbors, strategy):
    return sorted(neighbors.items(), key=lambda item: strategy(item[1]))

def by_distance(weights):
    return float(weights["distance"])

for neighbor, weights in sort_by(graph[nodes["london"]], by_distance):
    print(f"{weights['distance']:>3} miles, {neighbor.name}")

# BREADTH FIRST SEARCH USING A FIFO QUEUE
# you look for a node that satisfies a particular condition by exploring the graph in concentric layers or levels
# you start traversing the graph at a chosen source node and then at each step - you visit all immediate neighbors of the current node
# to avoid getting stuck in a loop of the graph contains cycles - keep track of the neighbors by putting them in a set and then checking with the in operator

import networkx as nx
from graph import City, load_graph

def is_twentieth_century(year):
    return year and 1901 <= year <= 2000

nodes, graph = load_graph("roadmap.dot", City.from_dict)
for node in nx.bfs_tree(graph, nodes["edinburgh"]):
    print("x", node.name)
    if is_twentieth_century(node.year):
        print("Found:", node.name, node.year)
        break

else:
    print("NMot found")

def order(neighbors):
    def by_latitude(city):
        return city.latitude
    return iter(sorted(neighbors, key=by_latitude, reverse=True))

for node in nx.bfs_tree(graph, nodes["edinburgh"], sort_neighbors=order):
    print("x", node.name)
    if is_twentieth_century(node.year):
        print("Found:", node.name, node.year)
        break

else:
    print("Not found")

# GENERAL IDEA OF THE BREADTH-FIRST SEARCH ALGORITHM

from queues import Queue

def breadth_first_traverse(graph, source):
    queue = Queue(source)
    visited = {source}
    while queue:
        yield (node := queue.dequeue())
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)

def breadth_first_search(graph, source, predicate):
    for node in breadth_first_traverse(graph, source):
        if predicate(node):
            return node

# instead of using a while loop along with the walrus operator to yield a dequeued node in one expression - can take advantage of the fact that custom queue is iterable by dequeuing elements using a for loop

def breadth_first_traverse(graph, source):
    queue = Queue(source)
    visited = {source}
    for node in queue:
        yield node
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)

from graph import (
    City,
    load_graph,
    breadth_first_traverse,
    breadth_first_search as bfs,
)

def is_twentieth_century(city):
    return city.year and 1901 <= city.year <= 2000

nodes, graph = load_graph("roadmap.dot", City.from_dict)
city = bfs(graph, nodes["edinburgh"], is_twentieth_century)
city.name

for city in breadth_first_traverse(graph, nodes["edinburgh"]):
    print(city.name)

def breadth_first_traverse(graph, source, order_by=None):
    queue = Queue(source)
    visited = {source}
    while queue:
        yield(node := queue.dequeue())
        neighbors = list(graph.neighbors(node))
        if order_by:
            neighbors.sort(key=order_by)
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)

def breadth_first_search(graph, source, predicate, order_by=None):
    for node in breadth_first_traverse(graph, source, order_by):
        if predicate(node):
            return node

# breadth first search algorithm guarantees traversing all connected nodes while searching for the one that satisfies the condition
# breadth first traversal is also the foundation for finding the shortest path between 2 nodes in a graph that is undirected & unweighted

# SHORTEST PATH USING BREADTH FIRST TRAVERSAL
# fewer the nodes on the path from source to destination - shorter the distance
# traversing the graph using the breadth first approach produces a path with the fewest nodesa

# using networkx to reveal shortest paths between 2 cities
import networkx as nx
from graph import City, load_graph

nodes, graph = load_graph("roadmap.dot", City.from_dict)

city1 = nodes["aberdeen"]
city2 = nodes["perth"]

for i, path in enumerate(nx.all_shortest_paths(graph, city1, city2), 1):
    print(f"{i}. ", " > ".join(city.name for city in path))

def shortest_path(graph, source, destination, order_by=None):
    queue = Queue(source)
    visited = {source}
    previous = {}
    while queue:
        node = queue.dequeue()
        neighbors = list(graph.neighbors(node))
        if order_by:
            neighbors.sort(key=order_by)
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)
                previous[neighbor] = node
                if neighbor == destination:
                    return retrace(previous, source, destination)

from collections import deque

def retrace(previous, source, destination):
    path = deque()

    current = destination
    while current != source:
        path.appendleft(current)
        current = previous.get(current)
        if current is None:
            return None

    path.appendleft(source)
    return list(path)

from graph import shortest_path

" > ".join(city.name for city in shortest_path(graph, city1, city2))

def by_latitude(city):
    return -city.latitude

" > ".join(
    city.name
    for city in shortest_path(graph, city1, city2, by_latitude)
)

def connected(graph, source, destination):
    return shortest_path(graph, source, destination) is not None

from graph import connected

connected(graph, nodes["belfast"], nodes["glasgow"])
connected(graph, nodes["belfast"], nodes["derry"])

# DEPTH FIRST SEARCH USING A LIFO QUEUE
# depth first traversal follows a path from the source node by plunging into the graph as deeply as possible before it backtracks to the last edge crossing and trying another branch

import networkx as nx
from graph import City, load_graph

def is_twentieth_century(year):
    return year and 1901 <= year <= 2000

nodes, graph = load_graph("roadmap.dot", City.from_dict)
for node in nx.dfs_tree(graph, nodes["edinburgh"]):
    print("x", node.name)
    if is_twentieth_century(node.year):
        print("Found:", node.name, node.year)
        break

else:
    print("Not found")

from queues import Queue, Stack

def depth_first_traverse(graph, source, order_by=None):
    stack = Stack(source)
    visited = set()
    while stack:
        if (node := stack.dequeue()) not in visited:
            yield node
            visited.add(node)
            neighbors = list(graph.neighbors(node))
            if order_by:
                neighbors.sort(key=order_by)
            for neighbor in reversed(neighbors):
                stack.enqueue(neighbor)

# because depth first traversal relies on stack data structure, you can take advantage of built in call stack to save current search path for later backtracking & write function recursively

def recursive_depth_first_traverse(graph, source, order_by=None):
    visited = set()

    def visit(node):
        yield node
        visited.add(node)
        neighbors = list(graph.neighbors(node))
        if order_by:
            neighbors.sort(key=order_by)
        for neighbor in neighbors:
            if neighbor not in visited:
                yield from visit(neighbor)

    return visit(source)

def breadth_first_search(graph, source, predicate, order_by=None):
    return search(breadth_first_traverse, graph, source, predicate, order_by)

def depth_first_search(graph, source, predicate, order_by=None):
    return search(depth_first_traverse, graph, source, predicate, order_by)

def search(traverse, graph, source, predicate, order_by=None):
    for node in traverse(graph, source, order_by):
        if predicate(node):
            return node

# INTERACTIVE PYTHON INTERPRETER SESSION
from graph import (
    City,
    load_graph,
    depth_first_traverse,
    depth_first_search as dfs,
)

def is_twentieth_century(city):
    return city.year and 1901 <= city.year <= 2000

nodes, graph = load_graph("roadmap.dot", City.from_dict)
city = dfs(graph, nodes["edinburgh"], is_twentieth_century)
city.name

for city in depth_first_traverse(graph, nodes["edinburgh"]):
    print(city.name)

# DJIKSTRA'S ALGORITHM USING A PRIORITY QUEUE
# build the shortest path three from a fixed source node to every other node in the graph
# trace back the path from the destination to the source node in the same way as you did before with the plain shortest-path algorithm
