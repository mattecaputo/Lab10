from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.bonifico import Bonifico


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_filiali() :
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database")
            return result

        cursor = conn.cursor(dictionary=True)
        query = " SELECT * FROM filiale "
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Filiale(**row))

        except Exception as e:
            print(f" Errore in read_all_filiali(): {e}")

        finally:
            cursor.close()
            conn.close()

        return result

    @staticmethod
    def read_all_bonifici():
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("Errore di connessione al database")
            return result

        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM bonifico
                WHERE id_filiale_origine IS NOT NULL
                    AND id_filiale_destinazione IS NOT NULL
                    AND id_filiale_origine <> id_filiale_destinazione
                """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Bonifico(**row))

        except Exception as e:
            print(f" Errore in read_all_bonifici: {e}")
        finally:
            cursor.close()
            conn.close()

        return result