from pipeline.pipeline_facade import HealthSentinelPipelineFacade

def run_pipeline():
    # Structural Pattern (Facade) usage
    facade = HealthSentinelPipelineFacade()
    facade.run_all()

if __name__ == "__main__":
    run_pipeline()
