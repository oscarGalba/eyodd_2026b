# Importando nodo
from s02t0201_linked_list import Node


class SinglyLinkList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def search(self, data):
        current = self.head
        while current:
            if str(current.data).lower() == str(data).lower():
                return current.data
            current = current.next
        return None

    def append(self, data):
        new_node = Node(data)
        if self.tail:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.tail = new_node
            self.head = new_node
        self.size += 1

    def append_at_location(self, data, index):
        if index < 1 or index > self.size + 1:
            raise IndexError(f"Índice {index} fuera de rango")

        new_node = Node(data)

        # Insertar al inicio de la lista
        if index == 1:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            self.size += 1
            return

        current = self.head
        prev = None
        position = 1

        while current is not None and position < index:
            prev = current
            current = current.next
            position += 1

        # Insertar al final
        if current is None:
            prev.next = new_node
            self.tail = new_node
            self.size += 1
            return

        # Insertar en posición intermedia
        new_node.next = current
        prev.next = new_node
        self.size += 1

    # Función de impresión vistosa en formato de nodos enlazados
    def print_list(self):
        # Códigos de color ANSI para terminal
        CYAN = "\033[96m"
        GREEN = "\033[92m"
        YELLOW = "\033[93m"
        GRAY = "\033[90m"
        BOLD = "\033[1m"
        RESET = "\033[0m"

        if not self.head:
            print(f"{GRAY}📭 Lista vacía (None){RESET}")
            return

        print(f"{BOLD}📊 Tamaño:{RESET} {self.size} nodos")
        print(f"{GREEN}HEAD:{RESET} {self.head.data}  |  {YELLOW}TAIL:{RESET} {self.tail.data}\n")

        current = self.head
        position = 1
        while current:
            print(f"  {GRAY}#{position}{RESET} {CYAN}[ {current.data} ]{RESET}")
            if current.next:
                print(f"       {GRAY}⬇{RESET}")
            else:
                print(f"       {GRAY}⬇{RESET}\n     {GRAY}None{RESET}")
            current = current.next
            position += 1


def main():
    # Colores para los encabezados y resultados
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

    my_list = SinglyLinkList()

    my_list.append("Strong bread flour")
    my_list.append("Fresh baker's yeast")
    my_list.append("sugar")
    my_list.append("Eggs")

    print(f"\n{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    print(f"{BLUE}{BOLD} 🔗 LISTA ENLAZADA INICIAL{RESET}")
    print(f"{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    my_list.print_list()

    print(f"\n{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    print(f"{BLUE}{BOLD} ➕ INSERTANDO 'salt' EN POSICIÓN 2{RESET}")
    print(f"{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    my_list.append_at_location("salt", 2)
    my_list.print_list()

    print(f"\n{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    print(f"{BLUE}{BOLD} 🔍 BÚSQUEDA DE ELEMENTOS{RESET}")
    print(f"{BLUE}{BOLD}═══════════════════════════════════════{RESET}")
    data_to_search = ["Salt", "pepper", "sugar"]
    for data in data_to_search:
        found_value = my_list.search(data)
        if found_value:
            print(f"  {GREEN}✔ Encontrado:{RESET} '{data}' ➔ ({found_value})")
        else:
            print(f"  {RED}✘ No encontrado:{RESET} '{data}'")
    print()


if __name__ == "__main__":
    main()
