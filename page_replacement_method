class Page_Replacement:    
    def __init__(self, txt):
        self.txt=txt
    def read_data(self):
        text_name=self.txt    
        f= open(text_name,'r')
        lines = f.read().splitlines()
        first_line_int=[]
        second_line_int=[]
        first_line=(lines[0].split())
        [first_line_int.append(int(i)) for i in first_line if i != ' ']
        num_pg_frame= first_line_int[1]
        Window_size= first_line_int[2]
        process_page_size= first_line_int[0]
        second_line=(lines[1].split())
        [second_line_int.append(int(i)) for i in second_line if i != ' ']
        reference_string = second_line_int	
        return reference_string, num_pg_frame, Window_size, process_page_size

    def MIN(self, reference_string , num_pg_frame):
        rs=reference_string
        print('text name= %s'%self.txt)
        faults,hits = 0,0
        pg_frames, pg_fault= [],' '
        occurs_in = [None for i in range(num_pg_frame)]
        print("MIN:\npageing|Frame\t",end='')
        [print(i,end=' ') for i in range(num_pg_frame)]           
        print(" |Fault")
        print('_'*int(num_pg_frame/3*30))
        for page in rs:
            if page in pg_frames:
                hits += 1
                pg_fault = ' '
            else:     
                faults += 1
                pg_fault = 'F'    
                if len(pg_frames)<num_pg_frame:
                    pg_frames.append(page)
                else:
                    for pg in pg_frames:
                        if pg not in rs[rs.index(page)+1:]:
                            pg_frames[pg_frames.index(pg)] = page
                            occurs_in = [None for i in range(num_pg_frame)]
                            break
                        else:
                            occurs_in[pg_frames.index(pg)] = rs[rs.index(page)+1:].index(pg)
                    else:
                        pg_frames[occurs_in.index(max(occurs_in))] = page           

            print("%d\t|\t"%page,end='')
            [print(x,end=' ') for x in pg_frames]                
            [print(' ',end=' ') for x in range(num_pg_frame-len(pg_frames))]                
            print(" |  %s  |"%pg_fault)
        print("\nTotal requests: %d\nTotal number of pg Hits: %d\nTotal number of pg Faults: %d\n\
Fault Rate: %0.2f%%\n%s"%(len(rs),hits, faults,(faults/len(rs))*100,'-'*45))

    def LRU(self, reference_string, num_pg_frame):
        faults,hits = 0,0
        pg_frames, pg_fault= [],' '
        print('text name= %s'%self.txt)
        print("LRU:\npageing|Frame\t",end='')
        [print(i,end=' ') for i in range(num_pg_frame)]           
        print(" |Fault")
        print('_'*int(num_pg_frame/3*30))
        for page in reference_string:
            if page in pg_frames:
                pg_frames.remove(page)       
                pg_frames.append(page)
                hits += 1
                pg_fault=' '
            else:
                faults +=1
                pg_fault='F'
                if(len(pg_frames) < num_pg_frame):
                    pg_frames.append(page)
                else:
                    pg_frames.remove(pg_frames[0])            
                    pg_frames.append(page)
            
            print("%d\t|\t"%page,end='')
            [print(x,end=' ') for x in pg_frames]                
            [print(' ',end=' ') for x in range(num_pg_frame-len(pg_frames))]                
            print(" |  %s  |"%pg_fault)
        print("\nTotal requests: %d\nTotal number of pg Hits: %d\nTotal number of pg Faults: %d\n\
Fault Rate: %0.2f%%\n%s"%(len(rs),hits, faults,(faults/len(rs))*100,'-'*45))
    
    def LFU(self, reference_string, num_pg_frame ):
        faults,hits = 0,0
        pg_frames, count_pg_frame, pg_fault= [],[],' '
        print('text name= %s'%self.txt)
        print("LFU:\npageing |Frame\t",end='')
        [print(i,end=' ') for i in range(num_pg_frame)]
        print(" |Fault")
        print('_'*int(num_pg_frame/3*30))

        for page in reference_string:
            if page in pg_frames:
                pg_frames.remove(page)
                pg_frames.append(page)
                count_pg_frame.append(page)
                hits += 1
                pg_fault=' '
            else:
                faults +=1
                pg_fault='F'
                if(len(pg_frames) < num_pg_frame):
                    pg_frames.append(page)
                    count_pg_frame.append(page)
                else:
                    counts = {}
                    for x in count_pg_frame:
                        if x in pg_frames:
                            if x in counts:
                                counts[x] += 1
                            else:
                                counts[x] = 1
                    min_values=([k for k,v in counts.items() if min(counts.values()) == v ])
                    if len(min_values)==1:
                        pg_frames.remove(min_values[0])
                        pg_frames.append(page)
                        count_pg_frame.append(page)
                    else:
                        for pg in pg_frames:
                            if pg in min_values:
                                del (pg_frames[pg_frames.index(pg)])
                                pg_frames.append(page)
                                count_pg_frame.append(page)
                                break
            print("%d\t|\t"%page,end='')
            [print(x,end=' ') for x in pg_frames]                
            [print(' ',end=' ') for x in range(num_pg_frame-len(pg_frames))]                
            print(" |  %s |"%pg_fault)
        print("\nTotal requests: %d\nTotal number of pg Hits: %d\nTotal number of pg Faults: %d\n\
Fault Rate: %0.2f%%\n%s"%(len(rs),hits, faults,(faults/len(rs))*100,'-'*45))

    def WS(self, reference_string, Window_size, process_page_size):
        rs,ws,pps=reference_string, Window_size,process_page_size
        faults, hits= 0,0
        ws_now, pg_fault, pg_in, pg_out= [], '  ', '  ', '  '
        pages_in_memory = ['-' for i in range(process_page_size)]
        print('text name= %s'%self.txt)
        print("WS:\npageing | Memory ",end='')
        [print(i,end=' ') for i in range(pps)]      
        print("|Fault | Pws | Qws |")
        print('_'*int(process_page_size/5*47))

        for page in range(len(rs)):
            if len(rs[:page])<(ws+1):
                ws_now=list(set(rs[:page]))
            else: 
                ws_now=list(set(rs[page-ws:page]))
            for pg in pages_in_memory:
                if pg in ws_now:
                    pg_out='  '
                elif rs[page]!= pg and pg not in ws_now and pg != '-': 
                    pages_in_memory[pages_in_memory.index(pg)]='-'
                    pg_out=(' %d'%(pg))
                    break
            if rs[page] not in pages_in_memory:
                faults += 1
                pg_fault='  F'
                pg_in=(' %d'%(rs[page]))
                pages_in_memory[rs[page]]=rs[page]
            else:
                pg_fault='   '
                hits += 1                
                pg_in='  '

            print("%d\t|\t "%rs[page],end='')
            [print(x,end=' ') for x in pages_in_memory]                               
            print("| %s  | %s  | %s  |" %(pg_fault, pg_in, pg_out))
        print("\nTotal requests: %d\nTotal number of pg Hits: %d\nTotal number of pg Faults: %d\n\
Fault Rate: %0.2f%%\n%s"%(len(rs),hits, faults,(faults/len(rs))*100,'-'*45))       

if __name__ == '__main__':
    txt_name='input6.txt'
    print('Page Replacement algorithms:\n%s'%('-'*45))
    P_R= Page_Replacement(txt_name)
    rs, npf, ws, pps=P_R.read_data()
    P_R.MIN(rs, npf)
    P_R.LRU(rs, npf)
    P_R.LFU(rs, npf)
    P_R.WS(rs, ws, pps)

