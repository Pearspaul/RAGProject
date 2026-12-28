1. Which strategy won, and on what dimension? (Accuracy?
Parse rate? Cost?)
I have evaluated four prompting strategies using 10 job posting snippets, results in 40 LLM extractions. Few-shot prompting achieved the highest accuracy of 3.0 out of 3 that is 100%,
followed by structured prompting 2.7 out of 3, chain of thought at 2.6 out of 3, and zero-shot at 2.5 out of 3. All four strategies achieved 100% parse rate. In terms of cost 
zero-shot was most cost-effective with $0.000313

2. What surprised you? Either a strategy worked better than
expected, or worse, or a specific snippet failed in a way
you didn't predict.
I expected the chain-of thought prompting would give better accuracy. Another thing was the LLM judge score is same for few-shot and zero-shot even though their accuracy are differnt 

3. For *your* capstone domain, which strategy would you reach
for first? Justify in 2-3 sentences.
Since few-shot prompting achieved better accuracy, I would choose few-shot prompting for my full-stack development. Providing relevant examples of API responses, code snippets could help the model to generate more accurate and consistant result. 
4. If you had another day, what would you try next? (Different
model? More snippets? Different prompts?)
I would include larger and more complex dataset and try differnt LLM models. also would experiment with combining differnt prompt techniques.
