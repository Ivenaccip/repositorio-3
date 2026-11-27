def main():
    nombre = input("¿Cómo te llamas? ").strip()
    if nombre:
        print(f"¡Hola, {nombre}!")
    else:
        print("¡Hola, mundo!")


if __name__ == "__main__":
    main()
