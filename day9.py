class Processor:
    def __init__(self, model):
        self.model = model

    def start(self):
        print(f"{self.model} started")

class Computer:
    def __init__(self, brand, processor):
        self.brand = brand
        self.processor = processor
    def turn_on(self):
        self.processor.start()
        print(self.brand)
    def __str__(self):
        return f"Computer: {self.brand}, Processor: {self.processor.model}"
    def __repr__(self):
        return f"Computer(brand={self.brand!r}, processor={self.processor.model!r})"

class ComputerShop:
    def __init__(self):
        self.computers = []
    def add_computer(self, computer):
        self.computer = computer
        self.computers.append(self.computer)
    def __len__(self):
        return len(self.computers)

proc1 = Processor("Intel")
proc2 = Processor("AMD")

pc1 = Computer("Asus", proc1)
pc2 = Computer("Lenovo", proc2)

shop = ComputerShop()

shop.add_computer(pc1)
shop.add_computer(pc2)

print(len(shop))