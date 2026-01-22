import sqlite3

conn = sqlite3.connect('database.db', check_same_thread=False) #nie sprawdza teraz czy jest to ten sam wątek przez co nie ma błędu
cursor = conn.cursor()

def selectDrivers():
    sql = "SELECT l.driverId, d.name FROM lineup l JOIN driver d ON d.id = l.driverId"
    cursor.execute(sql)
    return cursor.fetchall()

def selectAllDrivers():
    cursor.execute("SELECT id, name FROM driver")
    return cursor.fetchall()

def selectEvents():
    sql = "SELECT l.eventNameId, e.eventName FROM lineup l JOIN event e ON e.id = l.eventNameId"
    cursor.execute(sql)
    return cursor.fetchall()

def selectAllEvents():
    cursor.execute("SELECT id, eventName FROM event")
    return cursor.fetchall()

def selectTimes():
    sql = "SELECT l.eventTime, t.eventTimeId FROM lineup l JOIN time t ON t.id = l.eventTime"
    cursor.execute(sql)
    return cursor.fetchall()

def selectAllTimes():
    cursor.execute("SELECT id, eventTimeId FROM time")
    return cursor.fetchall()

def selectLineups():
    sql = """
    SELECT l.lineupId, d.name, e.eventName, t.eventTimeId
    FROM lineup l
    JOIN driver d ON d.id = l.driverId
    JOIN event e ON e.id = l.eventNameId
    JOIN time t ON t.id = l.eventTime
    """
    cursor.execute(sql)
    return cursor.fetchall()
        
def selectLineup(lineup_id):
    sql = """
    SELECT l.lineupId, d.name, e.eventName, t.eventTimeId
    FROM lineup l
    JOIN driver d ON d.id = l.driverId
    JOIN event e ON e.id = l.eventNameId
    JOIN time t ON t.id = l.eventTime
    WHERE l.lineupId = ?
    """
    cursor.execute(sql, (lineup_id,))
    return cursor.fetchall()



def selectLineupsByDriver(driver_id):
    sql = """
    SELECT l.lineupId, d.name, e.eventName, t.eventTimeId
    FROM lineup l
    JOIN driver d ON d.id = l.driverId
    JOIN event e ON e.id = l.eventNameId
    JOIN time t ON t.id = l.eventTime
    WHERE l.driverId = ?
    """
    cursor.execute(sql, (driver_id,))
    return cursor.fetchall()





    
