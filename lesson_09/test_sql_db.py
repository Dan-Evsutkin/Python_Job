from sqlalchemy import create_engine, inspect, text


db_connection_string = 'postgresql://postgres:1221@localhost:5432/postgres'

db = create_engine(db_connection_string)

def test_inspect_subject_table():
    inspector = inspect(db)
    tables = inspector.get_table_names()
    assert 'subject' in tables


def test_create_subject():
    connection = db.connect()
    sql = text('INSERT INTO subject (subject_id, subject_title) VALUES (:subject_id, :subject_title)')
    connection.execute(sql, {'subject_id': 99, 'subject_title': 'test'})
    connection.commit()
    connection.close()


def test_update_sudject():
    connection = db.connect()
    sql = text('UPDATE subject SET subject_title = :tit WHERE subject_id = :id')
    connection.execute(sql, {'tit': 'TEST', 'id': 99})
    connection.commit()
    connection.close()


def test_delete_subject():
    connection = db.connect()
    transaktion = connection.begin()
    sql = text('DELETE FROM subject WHERE subject_id = :id')
    connection.execute(sql, {'id': 99})
    transaktion.commit()
    connection.close()
