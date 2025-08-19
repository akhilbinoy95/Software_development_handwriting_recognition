import unittest

from singelton_register_screen import Singelton_Register_Screen
from new_user import NewUser

class Test_Singelton_Register_Screen(unittest.TestCase):

    def setUp(self):
        # Create an instance of Singelton_Register_screen before each test
        self.registerscreen = Singelton_Register_Screen()

    def tearDown(self):
         # reset after each test
         self.registerscreen.user_firstname.delete(0,'end')
         self.registerscreen.user_lastname.delete(0,'end')
         self.registerscreen.username.delete(0,'end')
         self.registerscreen.password.delete(0,'end')
         self.registerscreen.user_email.delete(0,'end')
         self.registerscreen.conpassword.delete(0,'end')
         
    
    def test_singelton_instance(self):
        # Check if the instance is indeed a singleton
        registerscreen2 = Singelton_Register_Screen()
        self.assertIs(self.registerscreen,registerscreen2)

    def test_get_user_firstname(self):
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.assertEqual(self.registerscreen.get_user_firstname(),"testfirstname")

    def test_get_user_lastname(self):
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.assertEqual(self.registerscreen.get_user_lastname(),"testlastname")

    def test_get_username(self):
        self.registerscreen.username.insert(0,"testusername")
        self.assertEqual(self.registerscreen.get_username(),"testusername")

    def test_get_user_email(self):
        self.registerscreen.user_email.insert(0,"test@email")
        self.assertEqual(self.registerscreen.get_user_email(),"test@email")

    def test_get_password(self):
        self.registerscreen.password.insert(0,"testpassword")
        self.assertEqual(self.registerscreen.get_password(),"testpassword")
    
    def test_get_conpassword(self):
        self.registerscreen.conpassword.insert(0,"testconpassword")
        self.assertEqual(self.registerscreen.get_conpassword(),"testconpassword")

    def test_create_new_user(self):
        # should return a new user
        newuser = self.registerscreen.create_new_user()
        self.assertIsInstance(newuser,NewUser)

    def test_check_empty_fields_empty(self):
        # Empty fields, should return True
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled(self):
        # All fields fielled should return False
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.password.insert(0,"testpassword")
        self.registerscreen.conpassword.insert(0,"testconpassword")

        self.assertFalse(self.registerscreen.check_empty_fields())

    def test_check_empty_fields_with_firstname(self):
        # firstname empty should return True
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.password.insert(0,"testpassword")
        self.registerscreen.conpassword.insert(0,"testconpassword")

        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled_with_lastname(self):
        # Empty lastname should return True
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.password.insert(0,"testpassword")
        self.registerscreen.conpassword.insert(0,"testconpassword")
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled_with_username(self):
        # Empty username should return True
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.password.insert(0,"testpassword")
        self.registerscreen.conpassword.insert(0,"testconpassword")
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled_with_email(self):
        # Empty email should return True
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.password.insert(0,"testpassword")
        self.registerscreen.conpassword.insert(0,"testconpassword")
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled_with_password(self):
        # Empty password should return True
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.conpassword.insert(0,"testconpassword")
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_chaek_empty_fields_filled(self):
        # Empty connpassword should return True
        self.registerscreen.user_firstname.insert(0,"testfirstname")
        self.registerscreen.user_lastname.insert(0,"testlastname")
        self.registerscreen.username.insert(0,"testusername")
        self.registerscreen.user_email.insert(0,"test@email")
        self.registerscreen.password.insert(0,"testpassword")
        self.assertTrue(self.registerscreen.check_empty_fields())

    def test_password_matched_true(self):
        # matched password should return True
        self.registerscreen.password.insert(0,"testmatchedpassword")
        self.registerscreen.conpassword.insert(0,"testmatchedpassword")
        self.assertTrue(self.registerscreen.password_matched())

    def test_password_matched_false(self):
        # not matched password should return False
        self.registerscreen.password.insert(0,"testmatchedpassword")
        self.registerscreen.conpassword.insert(0,"testNOTmatchedpassword")
        self.assertFalse(self.registerscreen.password_matched())

    def test_username_exists_true(self):
        # Existing username should return True
        self.registerscreen.username.insert(0,"shasi")
        self.assertTrue(self.registerscreen.username_exists())

    def test_username_exists_false(self):
        # not Existing username should return False
        self.registerscreen.username.insert(0,"testusername")
        self.assertFalse(self.registerscreen.username_exists())

    def test_register(self):
        pass

    


if __name__ == "__main__":
    unittest.main()