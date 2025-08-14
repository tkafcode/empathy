import pytest
from empathy.local.model import LocalModel

@pytest.fixture(params=[
    ('distilbert-base-uncased', 'embed'),
    ('gpt2', 'summarize'),
])
def model_instance(request):
    name, mode = request.param
    return LocalModel(model_name=name, mode=mode)

@pytest.mark.benchmark(group="inference_latency")
def test_inference_latency(benchmark, model_instance):
    result = benchmark(model_instance.process, "Benchmark latency input")
    assert result is not None

@pytest.mark.benchmark(group="output_consistency")
def test_output_consistency(model_instance):
    inp = "Repeatable output check."
    out1 = model_instance.process(inp)
    out2 = model_instance.process(inp)
    assert out1 == out2
