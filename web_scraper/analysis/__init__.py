# Analysis Package

from .data_processor import clean_data, deduplicate_products, sort_products_by_price, prepare_data_for_analysis
from .data_analyzer import analyze_data, save_data
from .price_history import (
    initialize_price_history,
    load_price_history,
    save_price_history,
    add_price_record,
    get_product_price_history,
    get_all_products,
    convert_price_history_to_dataframe
)
from .price_analyzer import (
    calculate_moving_average,
    detect_price_changes,
    analyze_price_trend,
    get_price_statistics,
    analyze_product_price_trend
)
from .price_visualizer import (
    plot_price_history,
    plot_price_trend,
    plot_price_distribution
)

__all__ = [
    'clean_data',
    'deduplicate_products',
    'sort_products_by_price',
    'prepare_data_for_analysis',
    'analyze_data',
    'save_data',
    'initialize_price_history',
    'load_price_history',
    'save_price_history',
    'add_price_record',
    'get_product_price_history',
    'get_all_products',
    'convert_price_history_to_dataframe',
    'calculate_moving_average',
    'detect_price_changes',
    'analyze_price_trend',
    'get_price_statistics',
    'analyze_product_price_trend',
    'plot_price_history',
    'plot_price_trend',
    'plot_price_distribution'
]