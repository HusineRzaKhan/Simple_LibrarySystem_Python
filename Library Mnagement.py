
#Submitted by:
                        #FA21-BSE-029 (Hussain Raza)
                        # FA21-BSE-038 (M. Hasnain Asif)


class Library:
    def __init__(self,list):
        self.booklist=list
        self.lendDict={}
        #list of lend books

    def displayBooks(self):
        print("We have following Books in our Library")
        print(self.booklist)

    def lendBook(self,user,book):
        if book not in self.lendDict:
            if book in self.booklist:
                self.lendDict.update({book:user})
                self.booklist.remove(book)
                print('Data has been uploaded, You can take it now')
                print('Thanks to lend books')
            else:
                print('Book is not present in Library')
           
        else:
            print(f'Book is already in use by {self.lendDict[book]}')
            
    def addBook(self,book):
        self.booklist.append(book)
        print('Book has been added in Library')
    
    def returnBook(self,book):
        if book in self.lendDict:
            self.lendDict.pop(book)
            self.booklist.append(book)
            print('Book is returned. Thanks')
        else:
            print('This book cannot be retured, because this book was not taken from the library')

    def searchbook(self,book):
        if book in self.booklist:
            print("Yes, book is present in Library")
        else:
            print("Book is not present")

    def removebook(self,book):
        if book in self.booklist:
            if book in self.lendDict:
                self.lendDict.pop(book)
            else:
                self.booklist.pop(book)
        else:
            print('Book is not the part of Library to be removed')
            
if __name__=='__main__':
    hussain=Library(['Asia','Subcontinent','Pakistan'])
    
    while(True):
        print('')
        print('Submitted by:')
        print('                      FA21-BSE-029 (Hussain Raza)')
        print('                      FA21-BSE-038 (M. Hasnain Asif)')
        print('')
        print('Welcome to Hussain Library')
        print('---------------------------------------')        
        print("Enter Your Choice to continue")
        print('1. Display Book')
        print('2. Lend Books')
        print('3. Add Books')
        print('4. Return Books')
        print('5. Search Book Presence')
        print('6. Remove a book permanently')
        print('7. Exit the program')
        print('__________________')
        
        user_choice=input()
        if user_choice not in ['1','2','3','4','5','6','7']:
            print('Invalid Choice')
            print('Choose again')
            print('____________')
            continue
        
        else:
            user_choice=int(user_choice)

        if user_choice==1:
            hussain.displayBooks()

        elif user_choice==2:
            book=input('Enter the name of Book you want to lend: ')
            user=input('Enter Your Name: ')
            hussain.lendBook(user,book)

        elif user_choice==3:
            book=input('Enter the name of Book you want to add: ')            
            hussain.addBook(book)
            
        elif user_choice==4:
            book=input('Enter the name of book you want to return: ')
            hussain.returnBook(book)

        elif user_choice==5:
            book=input('Enter the Book to search, whether it is present in Library or not: ')
            hussain.searchbook(book)

        elif user_choice==6:
            book=input('Enter the Book Name to remove permanently from the Library: ')
            hussain.removebook(book)

        elif user_choice==7:
            exit()
            
        print('Press q to Quit and c to Continue: ')
        print('____________________________')
        
        user_choice2=""
        while(user_choice2!="c" and user_choice2!='q'):
            user_choice2=input()
            
            if user_choice2=="q":
                exit()
            if user_choice2=="c":
                continue
