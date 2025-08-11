import grpc
import StringProcessor_pb2
import StringProcessor_pb2_grpc

def run():
    # 连接到gRPC服务器
    with grpc.insecure_channel('localhost:50051') as channel:
        # 创建客户端存根
        stub = StringProcessor_pb2_grpc.StringProcessStub(channel)
        
        # 构建批量请求
        batch_request = StringProcessor_pb2.BatchStringRequest(
            requests=[
                # 第一个请求：转大写
                StringProcessor_pb2.StringRequest(
                    input="oiginal_lower_case",
                    op=StringProcessor_pb2.StringRequest.UPPER
                ),
                # 第二个请求：转小写
                StringProcessor_pb2.StringRequest(
                    input="ORIGINAL_UPPER_CASE",
                    op=StringProcessor_pb2.StringRequest.LOWER
                ),
                # 第三个请求：翻转字符串
                StringProcessor_pb2.StringRequest(
                    input="Supercalifragilisticexpialidocious",
                    op=StringProcessor_pb2.StringRequest.REVERSE
                )
            ]
        )
        
        # 发送请求并获取响应
        response = stub.ProcessStrings(batch_request)
        print(f"服务器返回的处理结果: {response.result}")
        # 预期输出: "ABC bcd olleH"

if __name__ == '__main__':
    run()
