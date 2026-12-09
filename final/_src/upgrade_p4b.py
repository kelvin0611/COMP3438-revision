import pathlib
p=pathlib.Path('parts/P4-L4-6.html'); s=p.read_text()
def shots(sm, imgs, pts=None):
    im=''.join(f'<img src="img/{i}.jpg" alt="{i}" loading="lazy">' for i in imgs)
    li=('<ul>'+''.join(f'<li>{x}</li>' for x in pts)+'</ul>') if pts else ''
    return f'<details class="shot paper"><summary>{sm}</summary><div>{im}{li}</div></details>'
# 2025 B.4 demo
a='<p>背景：user app 用 ioctl 問 driver'
s=s.replace(a, shots('原卷：2025 B.4 題目 + 兩個程式 + 22 條小題（Page 6–11 of 45）',['pp-b4-04','pp-b4-05','pp-b4-06','pp-b4-07','pp-b4-08','pp-b4-09'])+
'''<h4>題目逐句睇</h4><ul class="read">
<li>「develop a driver called kernel_probe to let user probe various kernel information via the ioctl file manipulation system call」→ fops 要有 ioctl 欄位（新 kernel 叫 <code>unlocked_ioctl</code>）。</li>
<li>「The type of the request is specified by the request parameter … the format must be agreed upon between the user-land application and the kernel-land driver」→ 兩邊都 #define REQ_PROCESS_INFO 1 同一樣嘅 struct process_info。</li>
<li>「current is a kernel macro … pointer to the current process's task_struct」→ <code>task-&gt;pid</code>、<code>task-&gt;comm</code>。</li>
<li>Interaction：insmod 印 major = 250；<code>mknod /dev/kernel_probe_dev_file c 250 1</code> ⇒ user app 嘅檔名同 S_N = 1。</li>
<li>每格 1 分，填一個 identifier／expression；空格長度唔代表答案長度。</li></ul>
<div class="k3"><b>🔑 記呢幾點就夠</b>user：&lt;sys/ioctl.h&gt;、"/dev/kernel_probe_dev_file"、&amp;buf ｜ driver：&lt;linux/string.h&gt;、strncpy、copy_to_user + __user、open／unlocked_ioctl／release ｜ init：alloc_chrdev_region(&amp;devno…)、cdev_init(&amp;cdev, &amp;fops)、cdev_add(&amp;cdev, devno, N_D) ｜ exit：cdev_del(&amp;cdev)、unregister_chrdev_region(devno, N_D)。</div>
<div class="mark"><b>評分重點</b>每格 1 分，要一字不差（大細楷、&amp;、引號）。答案來源：Lab8 comp3438_hw.c 結構 + 卷尾 kernel source reference（cdev_init、cdev_add、copy_to_user 原型）。</div>
'''+a,1)
# 2024 Q1
a='<div class="practice"><span class="src">2024 Q1 · 15 分 · ledldriver.c（水果名）</span>'
s=s.replace(a, a+shots('原卷：2024 Q1（p.2–6）',['pp-q24-02','pp-q24-03','pp-q24-04','pp-q24-05','pp-q24-06'],['(a) user app 只有一行 bug；(b) 7 格揀 A–U；(c) 邊行話俾 kernel 知 handler 喺邊（2%）；(d) 邊行搵 major／minor（2%）。','識別字換咗水果名：先由 function 原型同 fops 認返身份。'])+
'<div class="k3"><b>🔑 記呢幾點就夠</b>(a) line 15 scanf 漏 &amp; ｜ (b) R、S、B（__exit）、C（__init）、M、L、F ｜ (c) line 64 cdev_add ｜ (d) line 61 alloc_chrdev_region。</div>'
'<div class="full"><b>完整英文答案（可以直接抄）</b><p>(a) Line 15: <code>scanf(" %c", cmd);</code> should pass the address <code>&amp;cmd</code>.</p><p>(b.1) R (b.2) S (b.3) B (b.4) C (b.5) M (b.6) L (b.7) F.</p><p>(c) Line 64: <code>cdev_add(&amp;mellon, apricot, N_D)</code> registers the cdev (whose fops is grape) with the kernel, so the kernel knows where to find the open/close/write handlers.</p><p>(d) Line 61: <code>alloc_chrdev_region(&amp;apricot, S_N, N_D, DRIVER_NAME)</code> finds the available major and minor numbers.</p></div>',1)
# 2023 Q1
a='<div class="practice"><span class="src">2023 Q1 · 15 分 · led1.c + led1app.c（選擇 A–X）</span>'
s=s.replace(a, a+shots('原卷：2023 Q1（p.2–6）',['pp-q23-02','pp-q23-03','pp-q23-04','pp-q23-05','pp-q23-06'],['15 格，每格揀 A–X 一個（選項按字母排）。','結構同 Lab8 一樣：write handler（copy_from_user）、fops、init（alloc_chrdev_region → MAJOR → cdev_init → cdev_add）、exit（cdev_del → unregister）。'])+
'<div class="k3"><b>🔑 記呢幾點就夠</b>(a) A (b) O (c) L (d) K (e) T (f) V (g) U (h) D (i) M (j) N (k) S (l) R (m) J (n) C (o) X。</div>'
'<div class="mark"><b>評分重點</b>每格 1%；write 方向 = copy_from_user(to=kernel, from=user buf)；app 只寫所以 O_WRONLY；scanf 要 &amp;input。</div>',1)
# short answers -> add English
eng={
'S1. Major number':('<div class="full"><b>完整英文答案</b><p>The major number identifies the device driver: it is the index of the driver in the character/block device driver table, so the kernel uses it to find the driver that handles a device file. The minor number is used inside the driver to distinguish the different devices it controls (e.g., three LEDs with minor numbers 0, 1, 2 obtained by MINOR(inode-&gt;i_rdev)). Device files created by mknod with the same major but different minor numbers are handled by the same driver.</p></div><div class="mark"><b>評分重點</b>Major = driver ID（table index）；minor = driver 內部分 device；舉例。出處 04 p.8、05-II p.15。</div>'),
'S2. 點解 driver':('<div class="full"><b>完整英文答案</b><p>The kernel and user virtual address spaces are separate, so a user pointer is not directly valid in kernel space and may point to memory the user is not allowed to access. copy_to_user and copy_from_user check the user address and safely transfer data between kernel memory and user memory; they return the number of bytes that could not be copied (0 on success).</p></div><div class="mark"><b>評分重點</b>Separate address space + 安全檢查 + return 值。出處 05-I p.12–13。</div>'),
'S3. 寫出由 driver':('<div class="full"><b>完整英文答案</b><ol><li>Put the driver source in drivers/char, add <code>obj-$(CONFIG_X) += x.o</code> to the Makefile and a config entry to Kconfig.</li><li>Run <code>make menuconfig</code> to build it as a loadable module and <code>make</code> to obtain x.ko; compile the user application.</li><li>Load the module with <code>insmod x.ko</code>; the init function registers the driver and prints the major number.</li><li>Create the device file with <code>mknod /dev/x c &lt;major&gt; &lt;minor&gt;</code>.</li><li>Run the application, which opens /dev/x and calls read/write/ioctl; remove the module with <code>rmmod x</code>.</li></ol></div><div class="mark"><b>評分重點</b>次序：build → insmod → mknod → run → rmmod。出處 05-I p.23–24、Quiz 2。</div>'),
'S4. Polling':('<div class="full"><b>完整英文答案</b><p>See <a href="P1-L1.html#p18">P1 2018 Q3</a> for the full English answer: polling repeatedly checks the device status (simple but wastes CPU in busy waiting); interrupt-based drivers let the device raise an IRQ so the CPU can do other work (efficient but needs handlers and race-condition protection). Interrupts are generally better for slow devices.</p></div>'),
}
for k,v in eng.items():
    i=s.find(k); j=s.find('</div></details>',i)
    s=s[:j]+v+s[j:]
p.write_text(s); print('ok')
