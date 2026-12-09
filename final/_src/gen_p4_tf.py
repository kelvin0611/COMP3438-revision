from mcqlib import *
tf=[
TF("L4","The major number identifies the device driver, while the minor number distinguishes devices handled by the same driver.",True,"04 p.8 黃框定義。","—","—","major、minor、driver table","調轉。","2017 Q2：寫定義 + LED 例子。"),
TF("L4","A device driver may call printf() and other C library functions.",False,"Driver 係 kernel 一部分，只可以用 kernel routines（04 p.18），用 printk。","—","—","kernel routines、printk","同名 function 實作唔同。","列 driver 編程注意事項。"),
TF("L4","Block device drivers interact directly with user requests, without the buffer cache.",False,"嗰個係 character driver；block driver 只同 buffer cache 交流（04 p.17）。","—","—","buffer cache、strategy","撈亂兩類。","比較 block vs character。"),
TF("L5","copy_from_user is used in the write handler to bring data from user space into kernel space.",True,"write：user → kernel。","—","—","copy_from_user、copy_to_user","read／ioctl 先用 copy_to_user。","2023 Q1(b)(c)。"),
TF("L5","cdev_init alone is enough for the kernel to start dispatching system calls to the driver.",False,"要 cdev_add 先正式登記（2024 Q1(c) 答 line 64）。","—","cdev_init 只係初始化結構、綁 fops。","cdev_init vs cdev_add","揀 cdev_init 嗰行。","寫 init 五步次序。"),
TF("L5","alloc_chrdev_region finds available major/minor numbers for the device.",True,"2024 Q1(d) 答 line 61。","—","—","dev_t、MAJOR、MINOR","同 register_chrdev（舊 API）撈亂。","init：alloc_chrdev_region → MAJOR → cdev_init → cdev_add。"),
TF("L5","In the exit function, cdev_del is called before unregister_chrdev_region.",True,"Lab8／2025 B.4 line 91–92：先 del 再 unregister（同 init 相反次序）。","—","—","reverse order","次序調轉。","寫 exit 兩行。"),
TF("L5","The device file must be created with mknod before insmod loads the module.",False,"要 insmod 先知 major（dmesg），之後先 mknod。","—","—","insmod → mknod","次序。","build → insmod → mknod → run → rmmod。"),
TF("L5","In the 2025 kernel_probe driver, the ioctl handler is placed in the fops field unlocked_ioctl.",True,"kernel 嘅 file_operations reference 有 unlocked_ioctl。","—","—","unlocked_ioctl、long return","寫 ioctl。","B.4.9。"),
TF("L6","A block driver's block_device_operations contains read and write functions.",False,"06 p.7：Note there are no read, write, as they are handled by the kernel。","—","—","request／strategy","當 char driver 咁寫。","三部分：ops、request、module management。"),
]
import json,pathlib
pathlib.Path('gen/p4_tf.json').write_text(json.dumps(tf,ensure_ascii=False).replace('</','<\\/')); print(len(tf))
p=pathlib.Path('parts/P4-L4-6.html'); s=p.read_text()
s=s.replace('<h2 id="mcq">七、MCQ</h2>','<h2 id="mcq">七、T/F + MC</h2>\n<h3>True／False（10 題，新格式解釋）</h3>\n<div class="mcq" data-set="TF"><script type="application/json">{{INC:gen/p4_tf.json}}</script></div>\n<h3>Multiple choice</h3>',1)
s=s.replace('<a href="#mcq">七、MCQ</a>','<a href="#mcq">七、T/F + MC</a>')
p.write_text(s)
