# 尾水管脉动阵列的相位辨识与分段查验

fixtures/program.txt 保存工位规程。fixtures/records.json 保存与之对应的合成设备能力及记录。

## 交换约定

span 左闭右开。pressurePhase 以当前 referenceKey 及 Hz 为属，旧 ref 不自动续用。distanceM 为两环距离。timingErrorMs 各盒相差范围。独立盒接入需切一个环，环内至少一头才保现场参照。

## 读取资料

fixtures/wire.json 含两次 TCP 连接的分片，十六进制内容拼接后为 UTF-8 的换行分隔 JSON。测试只用回环地址重新传送字节。channel 标明记录种类，session 是来源局部键，record 为原记录。分片边界没有消息含义。

使用 Python 3.11.2 和标准库。运行 python3 -m unittest discover 核对输入及回环通信，运行 python3 read_input.py 查看输入摘要。读取入口也接受同结构资料目录。manifest.json 保存规程和记录原件的 SHA-256。
