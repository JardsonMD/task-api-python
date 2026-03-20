import sqlite3

# INICIA O BANCO DE DADOS JA COM A TABELA "tasks"
def init_db():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

# CRIA UMA NOVA TAREFA NA TABELA "tasks"
def create_task(title, done):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", (title, done))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    nova_tarefa = {
        "id": task_id,
        "title": title,
        "done": done
    }
    return nova_tarefa

# RETORNA TODAS AS TAREFAS
def get_all_tasks():
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()
    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        })
    return tasks

# DELETA UMA TAREFA
def delete_task(task_id):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    output = cursor.rowcount
    conn.close()
    if output:
        return True
    else:
        return False

# ATUALIZA UMA TAREFA
def update_task(task_id, title, done):
    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return None
    new_title = title if title is not None else row[1]
    new_done = done if done is not None else row[2]
    cursor.execute("UPDATE tasks SET title = ?, done = ? WHERE id = ? ", (new_title, new_done, task_id))
    conn.commit()
    conn.close()
    tasks = get_all_tasks()
    for task in tasks:
        if task["id"] == task_id:
            return task
        
    return {"Message": "Tarefa não encontrada"}