"""
Extracted from project PDF, printed pages 25–26.
The PDF excerpt omits parts of the surrounding Flask app and some variables.
"""
# Login
def index():
    msg = ""
    if request.method == 'POST':
        uname = request.form['uname']
        pwd = request.form['pass']
        cursor = mydb.cursor()
        cursor.execute(
            'SELECT * FROM cs_register WHERE uname = %s AND pass = %s',
            (uname, pwd)
        )
        account = cursor.fetchone()
        if account:
            session['username'] = uname
            return redirect(url_for('userhome'))
        else:
            msg = 'Incorrect username/password!'

# Customer registration
def register():
    msg = ""
    mycursor = mydb.cursor()
    mycursor.execute("SELECT max(id)+1 FROM cs_register")
    maxid = mycursor.fetchone()[0]
    if maxid is None:
        maxid = 1

    if request.method == 'POST':
        name = request.form['name']
        mobile = request.form['mobile']
        email = request.form['email']
        uname = request.form['uname']
        pass1 = request.form['password']
        gender = request.form['gender']
        age = request.form['age']
        location = request.form['location']

        mycursor.execute(
            "SELECT count(*) FROM cs_register where uname=%s",
            (uname,)
        )
        cnt = mycursor.fetchone()[0]
        if cnt == 0:
            # SQL statement is split across lines in the source PDF.
            sql = """INSERT INTO cs_register
            (id,name,mobile,email,uname,pass,gender,offer_type,customer_id,age,location,rdate)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            # off_type, cusid and rdate are referenced in the PDF but not defined
            # in the extracted pages.
            val = (maxid, name, mobile, email, uname, pass1, gender,
                   off_type, cusid, age, location, rdate)
            mycursor.execute(sql, val)
            mydb.commit()
            msg = "success"
            return redirect(url_for('index'))
        else:
            msg = 'Already Exist'
