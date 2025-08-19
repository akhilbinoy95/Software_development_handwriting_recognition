import unittest
from tkinter import Tk
from singelton_home_screen import Singelton_Homescreen

class Test_Singleton_Homescreen(unittest.TestCase):

    def setUp(self):
        # Create an instance of Singelton_Homescreen before each test
        self.homescreen = Singelton_Homescreen()

    def tearDown(self):
        # reset after each test
        self.homescreen.username.delete(0, 'end')
        self.homescreen.password.delete(0, 'end')


    def test_singleton_instance(self):
        # Check if the instance is indeed a singleton
        homescreen2 = Singelton_Homescreen()
        self.assertIs(self.homescreen, homescreen2)

    def test_get_username(self):
        self.homescreen.username.insert(0, "testuser")
        self.assertEqual(self.homescreen.get_username(), "testuser")

    def test_get_password(self):
        self.homescreen.password.insert(0, "testpass")
        self.assertEqual(self.homescreen.get_password(), "testpass")

    def test_create_user(self):
        self.homescreen.username.insert(0, "testuser")
        self.homescreen.password.insert(0, "testpass")
        user = self.homescreen.create_user()
        self.assertEqual(user.get_user_name(), "testuser")
        self.assertEqual(user.get_user_passw(), "testpass")

    def test_check_empty_fields_empty(self):
        # Empty fields, should return True
        self.assertTrue(self.homescreen.check_empty_fields())
    
    def test_check_empty_fields_filled(self): 
        # Both fields filled, should return False
        self.homescreen.username.insert(0, "testuser")
        self.homescreen.password.insert(0, "testpass")
        self.assertFalse(self.homescreen.check_empty_fields())
    
    def test_check_empty_fields_with_username(self):
        # Username empty, should return True
        self.homescreen.password.insert(0, "testpass")
        self.assertTrue(self.homescreen.check_empty_fields())
    
    def test_check_empty_fields_with_password(self):
        # Password empty, should return True
        self.homescreen.username.insert(0, "testuser")
        self.assertTrue(self.homescreen.check_empty_fields())

        

    def test_check_valid_user_false(self):
    
        # Assuming the user doesn't exist in the database
        self.homescreen.username.insert(0, "testuser")
        self.homescreen.password.insert(0, "testpass")
        self.assertFalse(self.homescreen.check_valid_user())
    
    def test_check_valid_user_True(self):
        # Assuming the user exists in the database
        self.homescreen.username.insert(0, "shasi")
        self.homescreen.password.insert(0, "12345")
        self.assertTrue(self.homescreen.check_valid_user())
    
    def test_login(self):
        pass    

    def test_register_here(self):
        pass

if __name__ == "__main__":
    unittest.main()