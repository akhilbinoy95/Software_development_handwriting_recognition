import tensorflow as tf
from tensorflow.python.keras import Sequential
from tensorflow.python.keras.layers import Dense, Activation,Conv2D,MaxPooling2D
import numpy as np
from database_connector	import ImageDatabaseConnector

class Model():
    __instance = None

    def __new__(cls):
        if (cls.__instance==None):
            cls.__instance = \
                super(Model,cls).__new__(cls)
            
            cls.__instance.save_model()
            
        return cls.__instance
    
    def __train_model(self):
            imageDatabase = ImageDatabaseConnector()
            x_train_reshape,y_train_reshape,x_test_reshape,y_test_reshape=\
            imageDatabase.load_data()
            model = Sequential()
            model.add(Conv2D(64,(3,3),input_shape=x_train_reshape.shape[1:]))
            model.add(Activation("relu"))
            model.add(MaxPooling2D(pool_size=(2,2)))

            model.add(Conv2D(64,(3,3)))
            model.add(Activation("relu"))
            model.add(MaxPooling2D(pool_size=(2,2)))

            model.add(Conv2D(64,(3,3)))
            model.add(Activation("relu"))
            model.add(MaxPooling2D(pool_size=(2,2)))

            model.add(tf.keras.layers.Flatten())
            model.add(Dense(64))
            model.add(Activation("relu"))

            model.add(Dense(32))
            model.add(Activation("relu"))

            model.add(Dense(10))
            model.add(Activation("softmax"))


            model.compile(optimizer= "adam",loss = "sparse_categorical_crossentropy",metrics=["accuracy"])
            model.fit(x_train_reshape,y_train_reshape, epochs = 5, batch_size =10)
            return model
    def save_model(self):
         model = self.__train_model()
         self.__test_model(model)
         model.save("model/digit_rec.model")

    def __test_model(self,model):
        imageDatabase = ImageDatabaseConnector()
        x_train_reshape,y_train_reshape,x_test_reshape,y_test_reshape=\
            imageDatabase.load_data()
        loss,accuracy = model.evaluate(x_test_reshape,y_test_reshape)
        print(loss)
        print(accuracy)
        return loss,accuracy
    


