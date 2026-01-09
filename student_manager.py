class Student():
    def __init__(self,s_name,s_marks,s_cls,s_div):
        self.__s_name=s_name
        #self.__s_roll_no=s_roll_no
        self.__s_marks=s_marks
        self.__s_cls=s_cls
        self.__s_div=s_div

    def get_name(self):
        return self.__s_name
    def get_rollno(self):
        return self.__s_roll_no
    def get_marks(self):
        return self.__s_marks
    def get_cls(self):
        return self.__s_cls
    def get_div(self):
        return self.__s_div
    
    #def set_name(self,s_name):
    #    self.__s_name=s_name
    def set_rollno(self,s_roll_no):
        self.__s_roll_no=s_roll_no
    #def set_marks(self,s_marks):
    #    self.__s_marks=s_marks
    #def set_cls(self,s_cls):
    #    self.__s_cls=s_cls
    #def set_div(self,s_div):
    #    self.__s_div=s_div

def add_student(student_obj):
    try:
        s_roll_no=0
        file=open("student_data.txt","r")
        if file:
            info_list=read_file()
            for info in info_list:
                s_roll_no=int(info[1])
            s_roll_no=s_roll_no+1
            file.close()
    except FileNotFoundError:
            s_roll_no=100
            s_roll_no=s_roll_no+1
  
    with open("student_data.txt","a") as fa:
        fa.write(f"\n{student_obj.get_name()}\t")
        student_obj.set_rollno(s_roll_no)
        fa.write(f"{student_obj.get_rollno()}\t")
        fa.write(f"{student_obj.get_marks()}\t")
        fa.write(f"{student_obj.get_cls()}\t")
        fa.write(f"{student_obj.get_div()}")
        #fa.write("\n")

def read_file():
    info_list=[]
    with open("student_data.txt","r") as fr:
            for line in fr:
                info_list.append(line.strip().split("\t"))
    return(info_list)

def display_student_info(*args):
    info_list=read_file()
    #print(args[0])
    if (args):
        info=args[0]
        name_len=len(info[0])
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")
        print(f"\033[1m|  Name{" "*(name_len-4)}  |  Roll_No  |  Marks  |  Class  |  Division  |\033[0m")
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")
        print(f"\033[1m|\033[0m  \033[1;32m{info[0]}\033[0m{" "*((name_len)-len(info[0]))}  \033[1m|\033[0m  \033[1;32m{info[1]}\033[0m{" "*(7-len(info[1]))}  \033[1m|\033[0m  \033[1;32m{info[2]}\033[0m{" "*(5-len(info[2]))}  \033[1m|\033[0m  \033[1;32m{info[3]}\033[0m{" "*(5-len(info[3]))}  \033[1m|\033[0m  \033[1;32m{info[4]}\033[0m{" "*(8-len(info[4]))}  \033[1m|\033[0m")
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")
    else:
        l_name=[]
        for info in info_list:
            l_name.append(info[0])
        name_len=len(max(l_name))
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")
        print(f"\033[1m|  Name{" "*(name_len-4)}  |  Roll_No  |  Marks  |  Class  |  Division  |\033[0m")
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")
        for info in info_list:
            print(f"\033[1m|\033[0m  \033[1;32m{info[0]}\033[0m{" "*((name_len)-len(info[0]))}  \033[1m|\033[0m  \033[1;32m{info[1]}\033[0m{" "*(7-len(info[1]))}  \033[1m|\033[0m  \033[1;32m{info[2]}\033[0m{" "*(5-len(info[2]))}  \033[1m|\033[0m  \033[1;32m{info[3]}\033[0m{" "*(5-len(info[3]))}  \033[1m|\033[0m  \033[1;32m{info[4]}\033[0m{" "*(8-len(info[4]))}  \033[1m|\033[0m")
        print(f"\033[1m|{"-"*(name_len+49)}|\033[0m")

def search_by_rollno(s_roll_no):
    sflag=0
    info_list=read_file()
    for info in info_list:
        if s_roll_no in info:
            sflag=1
            display_student_info(info)
    if sflag==0:
        print("\033[1;31mInvalid Student Roll no. \033[0m")

def avg_mark(flag):
    total=0
    avg=[]
    info_list=read_file()
    if flag:
        for info in info_list:
            total=total+int(info[2])
        avg.append(total/len(info_list))
        return avg
        #return f"\033[1;32mOverall Average of all classes : {total/len(info_list)}\033[0m"
    else:
        group_list=[]
        while info_list:
            new_list=[]
            base = info_list[0]
            # group students with same class and section
            for student in info_list:
                if student[3] == base[3] and student[4] == base[4]:
                    new_list.append(student)
            group_list.append(new_list)
            for student in new_list:
                info_list.remove(student)
        
        for group in group_list:
            total=0
            if len(group)>0:
                for single in group:
                    total=total+int(single[2])
                avg.append([single[3],single[4],round(total/len(group),2)])
            else:
                avg.append([group[3],group[4],round(group[2]/len(group),2)])
                #avg.append(f"\033[1;32mAverage of class {group[3]} division {group[4]} : {group[2]/len(group)}\033[0m")
        return avg
                

while True:
    print("\n")
    print(f"\033[1;36m{"-"*70}\033[0m")
    print("\033[1;36mWelcome to Student Manager\033[0m".center(80," "))
    print(f"\033[1;36m{"-"*70}\033[0m")
    print("")
    print("\033[1m1.Add Student Details\033[0m")
    print("\033[1m2.Display Student Details\033[0m")
    print("\033[1m3.Search Student by Roll no.\033[0m")
    print("\033[1m4.Average of Classes\033[0m")
    print("\033[1m5.Exit\033[0m")
    choice=int(input("\033[1;33m\nPlease enter your choice : \033[0m"))

    match choice:
        case 1:
                s_name=input("\033[1m\nPlease enter Student Name : \033[0m")
                while (not s_name ):
                    print("\033[1;31mStudent name can not be null,Please enter valid student name!!\033[0m")
                    s_name=input("\033[1mPlease enter Student Name : \033[0m")       
                s_marks=input("\033[1mPlease enter the marks (0-100) : \033[0m")
                while ((not s_marks) or (int(s_marks) not in range(0,101)) ):
                    print("\033[1;31mStudent marks can not be null/out of range (0-100),Please provide valid student marks!!\033[0m")
                    s_marks=input("\033[1mPlease enter the marks (0-100) : \033[0m")
                s_cls=input("\033[1mPlease enter student standard/class : \033[0m")
                while (not s_cls ):
                    print("\033[1;31mStudent standard/class can not be null,Please provide valid student standard/class!!\033[0m")
                    s_cls=input("\033[1mPlease enter student standard/class : \033[0m")
                s_div=input("\033[1mPlease enter student division : \033[0m")
                while (not s_div ):
                    print("\033[1;31mStudent division can not be null,Please provide valid student division!!\033[0m")
                    s_div=input("\033[1mPlease enter student division : \033[0m")
                student=Student(s_name,s_marks,s_cls,s_div)
                add_student(student)
                print(f"\n\033[1;32mStudent Details Added\033[0m")
        case 2:
            print("\n")
            display_student_info()
        case 3:
            s_roll_no=input("\033[1m\nPlease enter the Roll no. to search : \033[0m") 
            
            search_by_rollno(s_roll_no)
        case 4:
            search=int(input("\033[1m\nPlease select:\n1.Overall Average\n2.Per class/division Average : \033[0m"))
            #print("\n")
            match search:
                case 1:
                    print("\n")
                    avg=avg_mark(flag=True)
                    #print(round(avg[0],3))
                    print(f"\033[1m|{"-"*41}|\033[0m")
                    print(f"\033[1m|  Class{" "*22}|  Average  |\033[0m")
                    print(f"\033[1m|{"-"*41}|\033[0m")
                    print(f"\033[1m|\033[0m  \033[1;32mOverall Classes/Divisions\033[0m{" "*2}\033[1m|\033[0m  \033[1;32m{round(avg[0],3)}\033[0m   \033[1m|\033[0m")
                    print(f"\033[1m|{"-"*41}|\033[0m")
                case 2:
                    print("\n")
                    avg=avg_mark(flag=False)
                    print(f"\033[1m|{"-"*34}|\033[0m")
                    print(f"\033[1m|  Class{" "*2}|  Division  |  Average  |\033[0m")
                    print(f"\033[1m|{"-"*34}|\033[0m")
                    for i in avg:
                        #print(i)
                        print(f"\033[1m|\033[0m  \033[1;32m{i[0]}\033[0m{" "*(5-len(i[0]))}  \033[1m|\033[0m  \033[1;32m{i[1]}\033[0m{" "*8} \033[1m|\033[0m  \033[1;32m{i[2]}\033[0m{" "*(7-len(str(i[2])))}  \033[1m|\033[0m")
                    print(f"\033[1m|{"-"*34}|\033[0m")
        case 5:
            break
        case _:
            print("\033[1;31mInvalid choice, Please select between 1 to 5 only!!\033[0m")

