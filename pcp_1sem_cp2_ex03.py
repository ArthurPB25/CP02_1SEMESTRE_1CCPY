# NOTAS GERAIS DIGITADAS PELO USUÁRIO:

checkpoint1 = float(input("Nota do Checkpoint 1: "))
checkpoint2 = float(input("Nota do Checkpoint 2: "))
checkpoint3 = float(input("Nota do Checkpoint 3: "))
sprint1 = float(input("Nota da sprint 1: "))
sprint2 = float(input("Nota da sprint 2: "))
global_solution = float(input("Nota da Global Solution: "))

#MÉDIA FINAL SEM PESO:

def media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution):
    if checkpoint1 == checkpoint2 == checkpoint3:
        primeiro_sem1 = (((checkpoint1 + checkpoint2 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint1 > checkpoint2 == checkpoint3:
        primeiro_sem1 = (((checkpoint1 + checkpoint2 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint2 > checkpoint1 == checkpoint3:
        primeiro_sem1 = (((checkpoint2 + checkpoint1 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint3 > checkpoint1 == checkpoint2:
        primeiro_sem1 = (((checkpoint3 + checkpoint1 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint1 > checkpoint3 and checkpoint2 > checkpoint3:
        primeiro_sem1 = (((checkpoint1 + checkpoint2 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint1 > checkpoint2 and checkpoint3 > checkpoint2:
        primeiro_sem1 = (((checkpoint1 + checkpoint3 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    elif checkpoint2 > checkpoint1 and checkpoint3 > checkpoint1:
        primeiro_sem1 = (((checkpoint2 + checkpoint3 + sprint1 + sprint2) / 4) * (40 / 100)) + global_solution * (60 / 100)

    print(f"Média final do semestre sem peso: {primeiro_sem1:.2f} de 10.0")
    return primeiro_sem1

#MÉDIA FINAL COM PESO

if checkpoint1 == checkpoint2 == checkpoint3:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre com peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint1 > checkpoint2 == checkpoint3:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre sem peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint2 > checkpoint1 == checkpoint3:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre sem peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint3 > checkpoint1 == checkpoint2:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre sem peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint1 > checkpoint3 and checkpoint2 > checkpoint3:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre com peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint1 > checkpoint2 and checkpoint3 > checkpoint2:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre com peso: {primeiro_sem2:.2f} de 4.0")

elif checkpoint2 > checkpoint1 and checkpoint3 > checkpoint1:
    primeiro_sem2 = (media_final_sem_peso(checkpoint1, checkpoint2, checkpoint3, sprint1, sprint2, global_solution)) * (40 / 100)
    print(f"Média final do semestre com peso: {primeiro_sem2:.2f} de 4.0")