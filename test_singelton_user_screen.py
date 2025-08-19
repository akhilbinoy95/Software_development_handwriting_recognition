import unittest
from unittest.mock import MagicMock 
from singelton_user_screen import Singelton_User_Screen

class Test_Singelton_User_Screen(unittest.TestCase):
    
    def setUp(self):
        self.userscreen= Singelton_User_Screen()

    def tearDown(self):
        self.userscreen.canvas.delete("all")
        pass

    def test_username_label(self):
        text = "Welcome shasi !"
        self.userscreen.set_username_label("shasi")
        self.assertEqual(self.userscreen.username_label.cget("text"),text)
    

 


if __name__ == "__main__":
    unittest.main()