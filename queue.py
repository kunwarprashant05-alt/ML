
class Queue:
    def __init__(self, size):
        self.queue = [None] * size
        self.size = size
        self.front = -1
        self.rear = -1

    def enqueue(self, item):
        if self.rear == self.size - 1:
            print('Queue overflow!!!!')
        else:
            if self.front == -1:
                self.front = 0
            self.rear += 1
            self.queue[self.rear] = item
            print(f"{item} is enqueued into the queue")

    def dequeue(self):
        if self.front == -1 or self.front > self.rear:
            print('Queue underflow!!!')
        else:
            removed = self.queue[self.front]
            self.queue[self.front] = None
            self.front += 1
            print(f"{removed} is dequeued from the queue")

    def peek(self):
        if self.front == -1 or self.front > self.rear:
            print("Queue underflow!!!")
        else:
            print(f'{self.queue[self.front]} is the frontmost value present in the queue')

    def display(self):
        if self.front == -1 or self.front > self.rear:
            print('Queue underflow')
        else:
            print('The items present in the queue are:')
            for i in range(self.front, self.rear + 1):
                print(self.queue[i])
def main():
    size = int(input('Enter the size of the queue: '))
    q = Queue(size)

    while True:
        print('\nMenu: Queue operations\n')
        print('1. Enqueue')
        print('2. Dequeue')
        print('3. Peek')
        print('4. Display')
        print('5. Exit')

        choice = input('Enter the choice to perform in the queue: ')

        if choice == '1':
            value = int(input('Enter the value to enqueue: '))
            q.enqueue(value)
        elif choice == '2':
            q.dequeue()
        elif choice == '3':
            q.peek()
        elif choice == '4':
            q.display()
        elif choice == '5':
            break
        else:
            print('Invalid choice! Please try again.')
if __name__ == "__main__":
    main()