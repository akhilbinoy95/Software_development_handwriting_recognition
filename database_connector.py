import sqlite3
import tensorflow as tf
import numpy as np

from user import User
from new_user import NewUser


class LoginDatabase:
    connection = sqlite3.connect("DataBase/login_database.db")
    cursor = connection.cursor() 
    cursor.execute("CREATE TABLE IF NOT EXISTS user(username VARCHAR PRIMARY KEY, first_name VARCHAR, last_name VARCHAR, email VARCHAR, password VARCHAR);")
        

    @staticmethod
    def is_existing_user(user:User):
        user_name = user.get_user_name()
        user_passw = user.get_user_passw()
        cursor=LoginDatabase.cursor.execute("SELECT * FROM user WHERE username = '" + user_name +"'and password ='" + user_passw + "'")
        row = cursor.fetchone()
        return row
    
    @staticmethod
    def is_existing_user_name(user_name):
        cursor=LoginDatabase.cursor.execute("SELECT * FROM user WHERE username = '" + user_name + "'")
        row = cursor.fetchone()
        return row
    
    @staticmethod
    def upload_data(new_user:NewUser):
        dict=new_user.get_user_data()
        LoginDatabase.cursor.execute("INSERT INTO user (username, first_name, last_name, email, password)VALUES ('"+ 
                                                     dict["user_name"] +"','"+ 
                                                     dict["first_name"] +"','"+ 
                                                     dict["last_name"] +"','"+ 
                                                     dict["email"] +"','"+ 
                                                     dict["password"] +"' )")
        LoginDatabase.connection.commit()
        LoginDatabase.close_connection()

    @staticmethod
    def close_connection():
        LoginDatabase.connection.close()

class ImageDatabaseConnector():
    __instance = None

    def __new__(cls):
        if (cls.__instance==None):
            cls.__instance = \
                super(ImageDatabaseConnector,cls).__new__(cls)
            
        return cls.__instance
   
    def __load_data_from_mnist(self):
        (x_train,y_train),(x_test,y_test) = tf.keras.datasets.mnist.load_data()
        return (x_train,y_train),(x_test,y_test)
    
    def __normalize_data(self):
        (x_train,y_train),(x_test,y_test)= self.__load_data_from_mnist()
        x_train_norm = tf.keras.utils.normalize(x_train, axis=1)
        y_train_norm = y_train
        x_test_norm = tf.keras.utils.normalize(x_test, axis=1)
        y_test_norm = y_test
        return x_train_norm,y_train_norm,x_test_norm,y_test_norm
    
    def __reshape_data (self):
        x_train_norm,y_train_norm,x_test_norm,y_test_norm=\
        self.__normalize_data()
        x_train_reshape = np.array(x_train_norm).reshape(-1,28,28,1)
        x_test_reshape = np.array(x_test_norm).reshape(-1,28,28,1)
        y_train_reshape = y_train_norm
        y_test_reshape = y_test_norm
        return  x_train_reshape,y_train_reshape,x_test_reshape,y_test_reshape
   
    def load_data(self):
        x_train_reshape,y_train_reshape,x_test_reshape,y_test_reshape=\
        self.__reshape_data()
        return x_train_reshape,y_train_reshape,x_test_reshape,y_test_reshape

