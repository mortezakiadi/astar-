#import re
#path_file = open("path.TXT", "r")
##path_splited= re.split(r'[()]', str(path_file))
##print (path_splited)
##path1=[", ".join(x.split()) for x in re.split(r'[()]', path_file) if x.strip()]
#
#path1 = [(line.strip()).split('(')) for line in path_file]
#
#path_file.close()
#
#print(path1)
import time
p1 = open("/usr/share/agent1_path.txt", "r")

lst1 = []
for line in p1:
  stripped_line = line.strip()
  stripped_line=stripped_line.replace(")", "),")
  #line_list = stripped_line.split("()")
  path1 = list(eval(stripped_line)) 
#  lst1.append(line_list)
#  path1=lst1[0]
  #final_path1= [i.strip("'") for i in path1]

#a_file.close()

#print(final_path1)
p2 = open("/usr/share/agent2_path.txt", "r")

lst2 = []
for line in p2:
  stripped_line = line.strip()
  #line_list = stripped_line.split("()")
  stripped_line=stripped_line.replace(")", "),")
  path2 = list(eval(stripped_line)) 
#  lst2.append(line_list)
#  path2=lst2[0]


p3 = open("/usr/share/agent3_path.txt", "r")

lst3 = []
for line in p3:
  stripped_line = (line.strip())
  #print (stripped_line)
  stripped_line=stripped_line.replace(")", "),")
  #print (stripped_line)
  path3 = list(eval(stripped_line)) 
#  print(res)
#  line_list = stripped_line.split(";")
#  print (line_list)
#  path3=[]
#  for i in range(len(line_list)):
#    #print (len(line_list()))
#    
#    path3.append(tuple(line_list[i].strip("'")))
#  print (path3)
#  #lst3.append(line_list)
#  #path3=lst3[0]
#  #path3=line_list.strip("'")
#  print (type(path3))
#  print (path3)
#  #path3=list(path3.split("()"))
#  print (type(path3))
#print (path3)
#agent_num=3
with open ("/usr/share/meta_planner_file.txt", "w") as file:
    AllPaths=[path1, path2, path3]
    paths_priority=[] # this list sets which agents path has to be executed first due to blocking issue
    #print (len(AllPaths))
    #print (f" this is AllPaths: {AllPaths}")
    for i in range(len(AllPaths)):
    #        print (f"i is {i}")
        #pick one of the paths
        this_path= AllPaths[i]
        #print (f"this_path is: {this_path}")
        #create a list to hold the other paths
        other_paths=[]
        for j in range(len(AllPaths)):
    #                print (f"j is {j}")
                if i !=j:
    #                continue
    #            else
                    other_paths.append(AllPaths[j])
                    #print (f"other_path is: {other_paths}")
                    #print (f"This is other_paths: {other_paths}")
        for other_path in other_paths:
            if this_path[-1] in other_path and (len(this_path) <= len(other_path)):
               # if this_path is not other_path:
                    #if (len(this_path) <= len(other_path)):
    #                        print (this_path[-1] in other_path)
    #                        print (len(this_path) <= len(other_path))
                        paths_priority.append("low")
    
    
        #print ("I am in else")
        paths_priority.append("no")
    print (f"The agent1 has {paths_priority[0]} priority")
    file.write ("The agent1 has " + paths_priority[0]+ " priority" + "\n")
    print (f"The agent2 has {paths_priority[1]} priority")
    file.write ("The agent1 has " + paths_priority[1]+ " priority"+ "\n")
    print (f"The agent3 has {paths_priority[2]} priority")
    file.write ("The agent1 has " +  paths_priority[2]+ " priority" +"\n")
    print ("---------------------------------")
    file.write ("---------------------------------" + "\n")
    #listing the steps and finding the waiting times
    #print (l1size)
    l1size=len(path1)
    print (f"number of steps in path1 is: {l1size}")
    file.write ("number of steps in path1 is: "+ str(l1size) +"\n")
    l2size=len(path2)
    print (f"number of steps in path2 is: {l2size}")
    file.write ("number of steps in path1 is: "+ str(l2size) +"\n")
    l3size=len(path3)
    print (f"number of steps in path3 is: {l3size}")
    file.write ("number of steps in path1 is: "+ str(l3size) +"\n")
    
    #print (l2size)
    maxsize=max(l1size, l2size,l3size)
    #print (maxsize)
    newpath1= path1[:maxsize] + [0]*(maxsize - len(path1))
    newpath2= path2[:maxsize] + [0]*(maxsize - len(path2))
    newpath3= path3[:maxsize] + [0]*(maxsize - len(path3))
    for x in range(maxsize):
        #print (x)
        try:
            newpath1[x]
        except:
            pass
        try:
            newpath2[x]
        except:
            pass
        try:
            newpath3[x]
        except:
            pass
        if newpath1[x]==newpath2[x] and (newpath1[x]!=0 or newpath2[x]!=0 ) :
            #push the path1 one step by adding a wait to current position
            templst= newpath1[x:]
            #print (path1[x])
            #print(path2[x])
            newpath1[x]=["w"]
            newpath1=newpath1[0:x]+newpath1[x]+templst
    
        if newpath1[x]==newpath3[x] and (newpath3[x]!=0 or newpath1[x]!=0):
            #push the path3 one step by adding a wait to current position
            templst= newpath3[x:]
            #print (path1[x])
            #print(path2[x])
            newpath3[x]=["w"]
            newpath3=newpath3[0:x]+newpath3[x]+templst
    
        if newpath2[x]==newpath3[x] and (newpath2[x]!=0 or newpath3[x]!=0) :
            #push the path2 one step by adding a wait to current position
            templst= newpath2[x:]
            #print (path1[x])
            #print(path2[x])
            newpath2[x]=["w"]
            newpath2=newpath2[0:x]+newpath2[x]+templst
        for i in range (3):
            if newpath1[x]==newpath2[x] or newpath1[x]==newpath3[x] or newpath2[x]==newpath3[x] and (newpath1[x]!=0 and newpath2[x]!=0 and newpath3[x]!=0):
                templst= newpath1[x:]
                newpath1[x]=["w"]
                newpath1=newpath1[0:x]+newpath1[x]+templst
    
    print ("")
    file.write("\n")
    print (f"Path for Agent 1 is:")
    file.write("Path for Agent 1 is:" +"\n")
    for i in range(maxsize):
        print (f"t{i}:{newpath1[i]}", end=' ')
        file.write("t"+ str(i)+":"+str(newpath1[i]) +" ")
        
    print ("")
    file.write ("\n")
    print("--------------")
    file.write("--------------")
    print ("")
    file.write ("\n")
    print (f"Path for Agent 2 is:")
    file.write ("Path for Agent 2 is:"+"\n")
    for i in range(maxsize):
        print (f"t{i}:{newpath2[i]}", end=' ')
        file.write("t"+str(i)+":"+str(newpath2[i]))
        
    print ("")
    file.write ("\n")
    print("--------------")
    file.write("--------------")
    print ("")
    file.write ("\n")
    print (f"Path for Agent 3 is:")
    file.write("Path for Agent 3 is:"+"\n")
    for i in range(maxsize):
        print (f"t{i}:{newpath3[i]}", end=' ')
        file.write("t"+str(i)+":"+str(newpath3[i]))
time.sleep(3600)