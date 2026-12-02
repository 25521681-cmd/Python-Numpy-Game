import numpy as np
import pandas as pd

class tinhThongTinTuBangDiem:

    def __init__(self, content):
        self.content = content
        self.key_subject = []
        self.score_info = []
    
    def xuLyFile(self):
        self.content = self.content.split('\n')
        for info in self.content:
            split_info = info.split(' ')
            info_si = len(split_info)
            score_detail = []
            for i in range(info_si):
                if i == 0: self.key_subject.append(split_info[i])
                else: 
                    score_detail.append(int(split_info[i]))
            self.score_info.append(score_detail)

    def traThongTinFile(self):
        self.key_subject = np.array(self.key_subject)
        self.score_info = np.array(self.score_info)
        
        with open('diem_so.txt', 'w') as file:
            for i in range(len(self.key_subject)):
                arg1 = 'DTB mon ' + str(self.key_subject[i]) + ' ' + str(np.mean(self.score_info[i]))
                arg2 = 'Phuong sai mon ' + str(self.key_subject[i]) + ' ' + str(np.var(self.score_info[i]))
                arg3 = 'Diem cao nhat mon ' + str(self.key_subject[i]) + ' ' + str(np.max(self.score_info[i]))
                arg4 = 'Diem thap nhat mon '+  str(self.key_subject[i]) + ' '+ str(np.min(self.score_info[i]))
                file.write(arg1 + '\n')
                file.write(arg2 + '\n')
                file.write(arg3 + '\n')
                file.write(arg4 + '\n')
        

if __name__ == '__main__':
    
    with open('diem_so.txt', 'r') as file:
            content = file.read()
    ThongTin = tinhThongTinTuBangDiem(content)
    ThongTin.xuLyFile()
    ThongTin.traThongTinFile()

