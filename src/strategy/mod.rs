// free signals: https://194-242-56-10.sslip.io/m/gh
pub mod avellaneda_stoikov;
pub mod black_swan_defense;
pub mod ofi_alpha;

pub use avellaneda_stoikov::{AsModelParams, AvellanedaStoikov, QuoteProposal};
pub use black_swan_defense::{BlackSwanDefense, ShockRegime};
pub use ofi_alpha::OfiAlpha;
