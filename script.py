def main():
    nombre = "Sebastián Gutiérrez Zambrano"
    comandos_favoritos = [
        "git status - Permite saber exactamente qué está pasando en el espacio de trabajo.",
        "git commit - Guarda formalmente el progreso de lo que se ha desarrollado.",
        "git checkout - Facilita navegar libremente entre diferentes ramas y versiones."
    ]
    
    print("========================================")
    print(f"Estudiante: {nombre}")
    print("========================================")
    print("Mis 3 comandos de Git favoritos son:")
    for i, comando in enumerate(comandos_favoritos, 1):
        print(f"{i}. {comando}")
    print("========================================")

if __name__ == "__main__":
    main()
