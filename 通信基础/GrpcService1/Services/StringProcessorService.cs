using Grpc.Core;
using System.Text;

namespace StringProcessor.Services
{
    public class StringProcessService : StringProcess.StringProcessBase
    {
        private readonly ILogger<StringProcessService> _logger;

        public StringProcessService(ILogger<StringProcessService> logger)
        {
            _logger = logger;
        }

        public override Task<StringResponse> ProcessStrings(BatchStringRequest request, ServerCallContext context)
        {
            var resultBuilder = new StringBuilder();
            bool isFirst = true;

            foreach (var req in request.Requests)
            {
                string processedString = req.Op switch
                {
                    StringRequest.Types.Operation.Upper => req.Input.ToUpper(),
                    StringRequest.Types.Operation.Lower => req.Input.ToLower(),
                    StringRequest.Types.Operation.Reverse => ReverseString(req.Input),
                    _ => req.Input
                };

                // 用空格分隔不同结果，第一个结果前不加空格
                if (!isFirst)
                {
                    resultBuilder.Append(" ");
                }
                resultBuilder.Append(processedString);
                isFirst = false;
            }

            _logger.LogInformation("处理完成，返回结果: {Result}", resultBuilder.ToString());

            return Task.FromResult(new StringResponse
            {
                Result = resultBuilder.ToString()
            });
        }

        // 字符串翻转
        private string ReverseString(string input)
        {
            char[] charArray = input.ToCharArray();
            Array.Reverse(charArray);
            return new string(charArray);
        }
    }
}
