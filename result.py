import datetime as dt

class Results:
    def __init__(self,prediction):
        self.prediction = prediction

    def is_valid_year(self ):
        if int(self.prediction) < 1500 or int(self.prediction) > 2300:
            return False
        else: 
            return True

    def is_leap_year(self):

        if int(self.prediction) % 400 ==0:
            return self.prediction +" is a Leap Year."
        else:
            if int(self.prediction) % 4 == 0 and int(self.prediction) %100 !=0:
                return self.prediction +" is a Leap Year."
            else:
                return self.prediction +" is not a Leap Year."

    def is_present_future_past_year(self):
        current_date = dt.datetime.now()
        current_year = current_date.year
        difference = int(self.prediction)-int(current_year)
        if difference>0:
            return self.prediction +" is " + str(difference) + " years in Future."
        else:
            if difference < 0:
                return self.prediction +" is " + str(abs(difference)) + " years in Past."
            else:
                return "We are living in Year "+self.prediction+"."
        



