import sqlite3
from flask import Flask, render_template,request,redirect
app=Flask(__name__)

notes=[]



@app.route("/")
def home():
    conn=get_db_connection()
    notes=conn.execute(
        "select * from notes"
    ).fetchall()
    conn.close()

    return render_template(
        "index.html",
        notes=notes
    )




@app.route("/add",methods=["POST"])
def add_note():
    note=request.form["note"]
    conn=get_db_connection()
    conn.execute("insert into notes (content) values (?)",
                 (note,)
                 )
    conn.commit()
    conn.close()
    return redirect("/")


@app.route("/delete/<int:id>")
def delete_note(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM notes WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")




def get_db_connection():
    conn=sqlite3.connect("notes.db")
    conn.row_factory=sqlite3.Row
    return conn


@app.route("/edit/<int:id>")
def edit_note(id):

    conn = get_db_connection()

    note = conn.execute(
        "SELECT * FROM notes WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit.html",
        note=note
    )



@app.route("/update/<int:id>", methods=["POST"])
def update_note(id):

    updated_note = request.form["note"]

    conn = get_db_connection()

    conn.execute(
        "UPDATE notes SET content=? WHERE id=?",
        (updated_note, id)
    )

    conn.commit()
    conn.close()

    return redirect("/")




if __name__=="__main__":
    app.run(debug=True)