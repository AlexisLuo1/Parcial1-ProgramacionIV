
import sys
from storage import Storage
from datetime import datetime


def input_non_empty(prompt):
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Por favor, ingrese un valor no vacío.")
        else:
            return val


def input_int(prompt, allow_empty=False):
    while True:
        val = input(prompt).strip()
        if val == "" and allow_empty:
            return None
        try:
            return int(val)
        except ValueError:
            print("Por favor, ingrese un número entero válido.")


def input_float(prompt, allow_empty=False):
    while True:
        val = input(prompt).strip()
        if val == "" and allow_empty:
            return None
        try:
            return float(val)
        except ValueError:
            print("Por favor, ingrese un número (ej. 12.34).")


def print_table(items):
    if not items:
        print("(sin artículos)")
        return
    headers = ["ID", "Nombre", "Categoría", "Cantidad", "Precio U.", "Descripción"]
    rows = []
    for it in items:
        rows.append([
            str(it.get("id", "")),
            it.get("name", ""),
            it.get("category", ""),
            str(it.get("quantity", "")),
            f"{it.get('unit_price', '')}",
            it.get("description", "")[:40]
        ])

    cols = list(zip(*([headers] + rows)))
    widths = [max(len(str(cell)) for cell in col) for col in cols]

    fmt = "  ".join("{:<%d}" % w for w in widths)
    print(fmt.format(*headers))
    print("-" * (sum(widths) + 2 * (len(widths) - 1)))
    for r in rows:
        print(fmt.format(*r))


def add_item(store: Storage):
    print("Registrar nuevo artículo")
    name = input_non_empty("Nombre: ")
    category = input_non_empty("Categoría: ")
    quantity = input_int("Cantidad (entero): ")
    unit_price = input_float("Precio unitario: ")
    description = input("Descripción (opcional): ").strip()

    item = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "unit_price": unit_price,
        "description": description,
        "created_at": datetime.utcnow().isoformat()
    }
    store.add_item(item)
    print("Artículo guardado correctamente.")


def list_items(store: Storage):
    items = store.list_items()
    print_table(items)


def search_items(store: Storage):
    print("Buscar artículos")
    kind = input("Buscar por (1) Nombre, (2) Categoría: ").strip()
    if kind == "1":
        q = input_non_empty("Nombre (o parte): ")
        results = store.search_by_name(q)
    else:
        q = input_non_empty("Categoría (o parte): ")
        results = store.search_by_category(q)
    print_table(results)


def edit_item(store: Storage):
    print("Editar artículo")
    ident = input_non_empty("ID del artículo a editar: ")
    try:
        ident = int(ident)
    except ValueError:
        print("ID inválido.")
        return
    item = store.get_by_id(ident)
    if not item:
        print("Artículo no encontrado.")
        return
    print("Dejar vacío para no modificar el campo.")
    name = input(f"Nombre [{item['name']}]: ").strip() or None
    category = input(f"Categoría [{item['category']}]: ").strip() or None
    quantity = input_int(f"Cantidad [{item['quantity']}]: ", allow_empty=True)
    unit_price = input_float(f"Precio unitario [{item['unit_price']}]: ", allow_empty=True)
    description = input(f"Descripción [{item.get('description','')}]: ").strip() or None

    updates = {}
    if name is not None:
        updates['name'] = name
    if category is not None:
        updates['category'] = category
    if quantity is not None:
        updates['quantity'] = quantity
    if unit_price is not None:
        updates['unit_price'] = unit_price
    if description is not None:
        updates['description'] = description

    if not updates:
        print("No se realizaron cambios.")
        return
    store.update_item(ident, updates)
    print("Artículo actualizado.")


def delete_item(store: Storage):
    print("Eliminar artículo")
    val = input_non_empty("Ingrese ID o Nombre del artículo: ")
    
    deleted = False
    try:
        ident = int(val)
        item = store.get_by_id(ident)
        if not item:
            print("No se encontró artículo con ese ID.")
            return
        ok = input(f"Eliminar '{item['name']}' (ID {ident})? [s/N]: ").strip().lower()
        if ok == 's':
            store.delete_by_id(ident)
            deleted = True
    except ValueError:
        
        matches = store.search_by_name(val)
        if not matches:
            print("No se encontraron artículos con ese nombre.")
            return
        if len(matches) == 1:
            it = matches[0]
            ok = input(f"Eliminar '{it['name']}' (ID {it['id']})? [s/N]: ").strip().lower()
            if ok == 's':
                store.delete_by_id(it['id'])
                deleted = True
        else:
            print("Se encontraron varias coincidencias:")
            print_table(matches)
            print("Elimine por ID para evitar ambigüedad.")

    if deleted:
        print("Artículo eliminado.")


def main():
    store = Storage('data.json')

    while True:
        print('\n== Gestión de Artículos ==')
        print('1) Registrar artículo')
        print('2) Listar todos')
        print('3) Buscar')
        print('4) Editar')
        print('5) Eliminar')
        print('0) Salir')
        choice = input('Seleccionar opción: ').strip()
        if choice == '1':
            add_item(store)
        elif choice == '2':
            list_items(store)
        elif choice == '3':
            search_items(store)
        elif choice == '4':
            edit_item(store)
        elif choice == '5':
            delete_item(store)
        elif choice == '0':
            print('Saliendo. ¡Hasta luego!')
            break
        else:
            print('Opción no válida.')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nInterrumpido. Salida segura.')
        sys.exit(0)
